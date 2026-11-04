# Python for Data Science — Week 5 Lecture Notes
**Course:** Python for Data Science  
**Lecturer:** Felix Biessmann  
**Date:** Wednesday, November 4, 2026  
**Topic:** NumPy — Numerical Computing in Python

---

## 1. Why NumPy?

Python lists are flexible but slow for numerical work. NumPy's `ndarray` is 10–1000x faster because:

- **Contiguous memory:** all elements stored back-to-back (CPU cache-friendly)
- **Type homogeneity:** one fixed type per array — no per-element boxing overhead
- **Vectorized C operations:** loops run in compiled C, not the Python interpreter

```python
import numpy as np

# Python list — dynamic types, slow
lst = [1, 2, 3, 4, 5]

# NumPy array — fixed type, fast
arr = np.array([1, 2, 3, 4, 5])
```

Fraud/risk example: computing risk scores across millions of transactions requires vectorized operations — Python loops can't keep up at eBay or AWS scale. NumPy is the foundation everything (pandas, sklearn, TensorFlow) builds on.

---

## 2. Creating Arrays

### 2.1 From Python data

```python
np.array([1, 2, 3])               # 1D from list: [1 2 3]
np.array([[1, 2], [3, 4]])        # 2D from nested list: 2x2 matrix
np.array([1.5, 2, 3], dtype=float)  # explicit dtype
```

### 2.2 Built-in constructors

```python
np.zeros(5)              # [0. 0. 0. 0. 0.]
np.ones((2, 3))          # 2x3 matrix of 1s
np.full((3, 3), 7)       # 3x3 matrix of 7s
np.eye(3)                # 3x3 identity matrix

np.arange(0, 10, 2)      # [0 2 4 6 8] — like range()
np.linspace(0, 1, 5)     # [0. 0.25 0.5 0.75 1.0] — 5 evenly spaced points
```

### 2.3 Random arrays

```python
np.random.random((2, 2))         # uniform [0, 1)
np.random.normal(0, 1, (3, 3))  # Gaussian, mean=0, std=1
np.random.randint(0, 10, 5)     # random integers in [0, 10)
```

---

## 3. Array Data Types

NumPy dtype determines how bytes are interpreted. The type is fixed for the whole array.

| dtype | Description | Range / Note |
|---|---|---|
| `bool_` | Boolean | True / False |
| `int_` | Default int (64-bit) | –2⁶³ to 2⁶³–1 |
| `int8` / `int16` / `int32` / `int64` | Signed integer | Increasing size |
| `uint8` / `uint16` / `uint32` / `uint64` | Unsigned integer | Non-negative only |
| `float_` | Default float (64-bit) | 64-bit IEEE 754 |
| `float16` / `float32` / `float64` | Floating point | 16/32/64 bit |

```python
arr = np.array([1, 2, 3], dtype=np.float32)
arr.dtype    # dtype('float32')

# Type coercion: int array → float if you divide
x = np.array([1, 2, 3])
(x / 2.0).dtype    # float64
```

---

## 4. Array Attributes

```python
x = np.random.normal(0, 1, (3, 4))

x.ndim      # 2            — number of dimensions
x.shape     # (3, 4)       — size along each axis
x.size      # 12           — total number of elements
x.dtype     # dtype('float64')
x.itemsize  # 8            — bytes per element
x.nbytes    # 96           — total bytes (size * itemsize)
```

---

## 5. Indexing and Slicing

### 5.1 1D arrays — same as Python lists

```python
x = np.array([10, 20, 30, 40, 50])

x[0]       # 10   — first element
x[-1]      # 50   — last element
x[1:3]     # [20 30]
x[::2]     # [10 30 50]  — every 2nd element
x[::-1]    # [50 40 30 20 10]  — reversed
```

### 5.2 2D arrays

```python
grid = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])

grid[0, 0]      # 1   — row 0, col 0
grid[1, 2]      # 6   — row 1, col 2
grid[:2, :2]    # top-left 2x2 subarray
grid[0, :]      # first row: [1 2 3]
grid[:, 1]      # second column: [2 5 8]
```

### 5.3 Views vs copies — critical difference

**NumPy slices return views, not copies.** Modifying the slice modifies the original.

```python
x = np.array([1, 2, 3, 4, 5])
sub = x[1:4]    # view — same memory
sub[0] = 99
x               # [1 99 3 4 5] — x is modified!

# To get a copy:
sub = x[1:4].copy()
```

This is different from Python lists, where `lst[1:4]` always returns a new list.

---

## 6. Boolean Indexing

Filter array elements by a condition. Returns only elements where condition is True:

```python
grid = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])

grid[grid > 5]      # [6 7 8 9] — flat array of matching elements

# Fraud example: flag high-risk scores
scores = np.array([0.1, 0.9, 0.3, 0.8, 0.2])
high_risk = scores[scores > 0.7]  # [0.9 0.8]

# Count how many are high-risk
(scores > 0.7).sum()   # 2
```

---

## 7. Fancy Indexing

Index with an array of indices to select arbitrary elements:

```python
x = np.array([10, 20, 30, 40, 50])
ind = np.array([0, 2, 4])
x[ind]    # [10 30 50]

# 2D — shape of result matches shape of index array
ind = np.array([[0, 2],
                [1, 3]])
x[ind]    # [[10 30],
           #  [20 40]]
```

---

## 8. Reshaping Arrays

```python
x = np.arange(1, 10)      # [1 2 3 4 5 6 7 8 9]
x.reshape(3, 3)            # 3x3 matrix (must be same total size)

# Row vector (1 row, N columns)
x = np.array([1, 2, 3])
x.reshape(1, -1)   # shape (1, 3)
# or:
x[np.newaxis, :]   # same result

# Column vector (N rows, 1 column)
x.reshape(-1, 1)   # shape (3, 1)
# or:
x[:, np.newaxis]   # same result
```

The `-1` in reshape means "figure out this dimension automatically."

---

## 9. Concatenation and Splitting

### 9.1 Concatenation

```python
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

np.concatenate([x, y])         # [1 2 3 4 5 6]

# 2D arrays
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

np.vstack([A, B])   # stack vertically (rows):  4x2 result
np.hstack([A, B])   # stack horizontally (cols): 2x4 result
```

### 9.2 Splitting

```python
x = np.array([1, 2, 3, 4, 5, 6])
x1, x2, x3 = np.split(x, [2, 4])
# x1=[1 2], x2=[3 4], x3=[5 6]
```

---

## 10. UFuncs — Vectorized Operations

**UFuncs (Universal Functions)** apply element-wise operations using compiled C — far faster than Python loops.

```python
x = np.array([1.0, 2.0, 3.0, 4.0])

# Arithmetic (all element-wise)
x + 5       # [6. 7. 8. 9.]
x * 2       # [2. 4. 6. 8.]
x ** 2      # [1. 4. 9. 16.]
x // 2      # floor division
x % 2       # modulo

# Two-array operations
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
a + b       # [5 7 9]
a * b       # [4 10 18]

# Math functions
np.abs(x)
np.exp(x)
np.log(x)
np.sin(x)
np.sqrt(x)
```

> **Why so fast?** A Python `for` loop has interpreter overhead on every iteration. UFuncs push the loop into C — no Python per element. For 1 million elements this is ~1000x faster.

---

## 11. Aggregation Functions

Reduce an array to a single summary value:

```python
x = np.array([1, 2, 3, 4, 5])

np.sum(x)       # 15
np.prod(x)      # 120
np.mean(x)      # 3.0
np.std(x)       # standard deviation
np.var(x)       # variance
np.min(x)       # 1
np.max(x)       # 5
np.argmin(x)    # 0  — index of minimum
np.argmax(x)    # 4  — index of maximum
np.median(x)    # 3.0
np.percentile(x, 25)   # first quartile
np.any(x > 3)   # True  — any element > 3?
np.all(x > 0)   # True  — all elements > 0?
```

### 11.1 NaN-safe versions

If your array has missing values (`np.nan`), use `nan*` versions:

```python
x = np.array([1.0, 2.0, np.nan, 4.0])

np.sum(x)        # nan  — NaN propagates!
np.nansum(x)     # 7.0  — ignores NaN
np.nanmean(x)    # 2.333...
np.nanmin(x)     # 1.0
np.nanmax(x)     # 4.0
```

### 11.2 Aggregating along axes

For 2D arrays, `axis=0` aggregates down rows (column-wise), `axis=1` aggregates across columns (row-wise):

```python
M = np.array([[1, 2, 3],
              [4, 5, 6]])

M.sum(axis=0)   # [5 7 9]  — sum each column
M.sum(axis=1)   # [6 15]   — sum each row
M.mean(axis=0)  # [2.5 3.5 4.5]
```

Fraud example: `risk_scores.mean(axis=0)` gives average score per feature column; `risk_scores.mean(axis=1)` gives average score per account.

---

## 12. Sorting

```python
x = np.array([3, 1, 4, 1, 5, 9, 2, 6])

np.sort(x)       # [1 1 2 3 4 5 6 9] — returns sorted copy
np.argsort(x)    # [1 3 6 0 2 4 7 5] — indices that would sort x

# Sort in-place
x.sort()         # modifies x directly

# Partial sort — get indices of k smallest
np.partition(x, 3)    # first 3 positions are the 3 smallest (not sorted)
```

Fraud example: `np.argsort(risk_scores)[-10:]` gets the 10 highest-risk account indices.

---

## 13. Saving and Loading Arrays

```python
# Save a single array
arr = np.array([1, 2, 3, 4, 5])
np.save("my_array.npy", arr)      # saves to file
loaded = np.load("my_array.npy")  # loads back

# Save multiple arrays to one file
np.savez("arrays.npz", a=arr1, b=arr2)
data = np.load("arrays.npz")
data["a"]   # access by name
```

---

## 14. Linear Algebra

NumPy includes linear algebra operations essential for ML.

### 14.1 Matrix multiplication

```python
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

A.dot(B)     # matrix multiply
A @ B        # same — @ operator (Python 3.5+)
```

> `*` is **element-wise** multiplication. `@` or `.dot()` is **matrix** multiplication.

### 14.2 Transpose

```python
A.T    # swap rows and columns
```

### 14.3 Matrix inverse

```python
np.linalg.inv(A)         # A⁻¹  (requires square, invertible matrix)
A @ np.linalg.inv(A)     # ≈ identity matrix
```

### 14.4 Eigendecomposition

Decomposes a matrix `A` into eigenvalues λ and eigenvectors v:  
`A @ v = λ * v`

```python
eigenvalues, eigenvectors = np.linalg.eig(A)
```

Fraud/ML application: Principal Component Analysis (PCA) for dimensionality reduction uses eigendecomposition of the covariance matrix to find the directions of maximum variance.

### 14.5 Generating correlated Gaussian data

A common ML technique: use matrix operations to create synthetic data with controlled correlation structure.

```python
mean = [0, 0]
cov = [[1, 0.8],    # covariance matrix
       [0.8, 1]]    # strong positive correlation

data = np.random.multivariate_normal(mean, cov, size=1000)
# data.shape: (1000, 2)
```

This generates two correlated features — useful for simulating correlated fraud signals (e.g., account age and transaction volume tend to correlate in legitimate accounts).

---

## 15. Practical Examples

### Example 1: US Presidents' average height

```python
heights = np.array([189, 170, 189, 163, 183, 171, 185, 168, 173, 183])

print("Mean height:  ", heights.mean())       # 182.5 cm
print("Std deviation:", heights.std())
print("Min height:   ", heights.min())
print("Max height:   ", heights.max())
```

### Example 2: Risk score analysis

```python
# Simulate risk scores for 1000 accounts
scores = np.random.beta(2, 5, 1000)   # skewed toward low risk

# Summary stats
print(f"Mean risk:    {scores.mean():.3f}")
print(f"High risk (>0.7): {(scores > 0.7).sum()}")
print(f"Top 1% threshold: {np.percentile(scores, 99):.3f}")

# Get indices of top 10 riskiest
top10_idx = np.argsort(scores)[-10:]
```

---

## 16. NumPy vs Python Lists — Summary

| Feature | Python list | NumPy ndarray |
|---|---|---|
| Element types | Mixed | Fixed (one dtype) |
| Memory layout | Pointers to objects | Contiguous bytes |
| Speed (arithmetic) | Slow (Python loops) | Fast (C, vectorized) |
| Slicing returns | Copy | View |
| Mathematical ops | Manual loops | UFuncs, broadcasting |
| Multi-dimensional | Nested lists | Native n-dimensional |

---

## Key Syntax Summary

```python
import numpy as np

# Creation
np.array([1, 2, 3])           # from list
np.zeros((m, n))              # zeros
np.ones((m, n))               # ones
np.arange(start, stop, step)  # range
np.linspace(start, stop, n)   # n evenly spaced
np.random.normal(mu, sigma, shape)

# Attributes
arr.ndim, arr.shape, arr.size, arr.dtype, arr.nbytes

# Indexing (views, not copies)
arr[i]           # 1D element
arr[i, j]        # 2D element
arr[1:4]         # slice
arr[arr > 5]     # boolean index
arr[ind]         # fancy index

# Reshape / combine
arr.reshape(m, n)
np.vstack([A, B])
np.hstack([A, B])
np.concatenate([x, y])

# UFuncs — element-wise, fast
arr + arr2, arr * 2, np.sqrt(arr), np.exp(arr)

# Aggregation
np.sum(arr), np.mean(arr), np.std(arr)
np.min(arr), np.max(arr), np.argmin(arr), np.argmax(arr)
np.nanmean(arr)             # NaN-safe
arr.sum(axis=0)             # along axis

# Sort
np.sort(arr)
np.argsort(arr)

# Save / load
np.save("file.npy", arr)
np.load("file.npy")

# Linear algebra
A @ B                       # matrix multiply
A.T                         # transpose
np.linalg.inv(A)            # matrix inverse
np.linalg.eig(A)            # eigenvalues, eigenvectors
```
