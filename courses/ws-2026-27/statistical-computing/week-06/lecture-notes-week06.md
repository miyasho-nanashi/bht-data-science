# Statistical Computing — Week 6: Control Structures, Functions & Matrices

**Course:** Statistical Computing | **Lecturer:** Prof. Dr. Ulrike Grömping  
**Date:** 2026-11-11 (Week 6)  
**Exercise covered:** Exercise 07 (Control Structures)  
**Lecture topics:** S3 methods, Matrices & Arrays, drop=FALSE, apply family, Reading data

---

## The Big Idea

Week 6 is a programming-heavy week. You learn to write **control structures** (loops, functions with branching logic) and use R's **matrix tools**. These skills underlie every serious data-science pipeline — think of a while loop checking whether a fraud model's standard error is small enough before stopping, or apply() computing fraud rates across product categories.

---

## Part 1: Control Structures — `for` Loops

A `for` loop repeats a block of code for each value in a sequence.

**Syntax:**
```r
for (variable in sequence) {
  # code that runs once per value
}
```

**Example 1.1 — Geometric series Σ 0.5^i, i=1 to 10:**

```r
result <- 0
for (i in 1:10) {
  result <- result + 0.5^i
}
result   # 0.9990234
```

**Step-by-step trace:**

| i | 0.5^i | Running total |
|---|-------|--------------|
| 1 | 0.500 | 0.500 |
| 2 | 0.250 | 0.750 |
| 3 | 0.125 | 0.875 |
| … | … | … |
| 10 | 0.000977 | 0.9990234 |

The geometric series Σ q^i converges to q/(1−q) for |q| < 1. For q=0.5: 0.5/0.5 = 1. We get 0.999 because we stop at i=10.

**Wrapping in a function:**

```r
geomSeries <- function(q, n) {
  result <- 0
  for (i in 1:n) {
    result <- result + q^i
  }
  return(result)
}

geomSeries(0.5, 10)   # 0.9990234
geomSeries(0.5, 100)  # effectively 1
```

---

## Part 2: Control Structures — `while` Loops

A `while` loop keeps running as long as a condition is TRUE. Use it when you don't know in advance how many iterations you need.

**Syntax:**
```r
while (condition) {
  # code that runs while condition is TRUE
}
```

**Example 1.2 — Run until change drops below 1e-6:**

```r
S_prev <- 0
n      <- 1
S_curr <- 0.5^1   # start with first term

while (abs(S_curr - S_prev) >= 1e-6) {
  S_prev <- S_curr
  n      <- n + 1
  S_curr <- S_curr + 0.5^n
}
S_curr   # 0.9999981
n        # 20 — stopped at the 20th term
```

> **Stopping rule:** Each iteration adds 0.5^n. When the new term is smaller than 1e-6, the loop stops. 0.5^20 ≈ 9.5e-7 < 1e-6, so we stop at n=20.

**Comparison:**

| Approach | Result | Terms used |
|----------|--------|-----------|
| `for` (n=10) | 0.9990234 | 10 |
| `while` (tol=1e-6) | 0.9999981 | 20 |
| True limit | 1.0000000 | ∞ |

---

## Part 3: Functions with Default Arguments and `if`-`else`

**Default arguments:** allow a function to have optional parameters.

```r
# n has a default of NULL — user doesn't have to supply it
geomSeries <- function(q, n = NULL, tol = 1e-6) {
  
  if (!is.null(n)) {
    # Fixed n: use for loop
    result <- 0
    for (i in 1:n) {
      result <- result + q^i
    }
    
  } else {
    # No n given: use while loop until convergence
    S_prev <- 0
    n_iter <- 1
    result <- q^1
    while (abs(result - S_prev) >= tol) {
      S_prev <- result
      n_iter <- n_iter + 1
      result <- result + q^n_iter
    }
  }
  
  return(result)
}
```

**Usage:**
```r
geomSeries(0.5, n = 10)       # for-loop path → 0.9990234
geomSeries(0.5)               # while-loop path → 0.9999981 (tol default)
geomSeries(0.5, tol = 1e-10)  # tighter tolerance → runs more iterations
```

> **`is.null(x)`** returns TRUE if x is NULL (i.e. not provided). The `!` negates it, so `!is.null(n)` means "n was provided".

**`if`-`else` syntax:**

```r
if (condition) {
  # run when TRUE
} else {
  # run when FALSE
}
```

**Common error:** `else` must be on the same line as the closing `}`, or R thinks the `if` block is complete.

---

## Part 4: The √N Law — `meanVarSdSe()` Function

The **√N law** (or standard error law) says: the standard error of the sample mean shrinks as 1/√N.

**SE formula:**
```
se = sd / √N
```

Where N is the sample size (excluding NAs). Double N → se shrinks by 1/√2 ≈ 0.71.

**Exercise 2.1 — Write `meanVarSdSe()`:**

```r
meanVarSdSe <- function(x, ...) {
  n  <- sum(!is.na(x))       # count non-NA values
  m  <- mean(x, ...)         # pass ... to mean (e.g. na.rm = TRUE)
  v  <- var(x, ...)
  s  <- sd(x, ...)
  se <- s / sqrt(n)
  
  c(mean = m, var = v, sd = s, se = se)   # named vector of 4 values
}
```

**Key details:**
- `...` (dot-dot-dot): passes extra arguments through to `mean()`, `var()`, `sd()`. Lets you do `meanVarSdSe(x, na.rm = TRUE)`.
- `sum(!is.na(x))`: counts TRUE values in the logical vector `!is.na(x)` = count of non-NA elements.
- Returns a **named vector** so you can index by name: `result["se"]`.

**Test it:**
```r
x <- c(1, 2, 3, 4, NA)
meanVarSdSe(x)                     # n=5, NAs still counted → se uses n=5
meanVarSdSe(x, na.rm = TRUE)       # n=4, mean computed without NA → se uses n=4
```

---

## Part 5: The √N Law — Convergence Loop

**Setup — Exercise 2.2:**

Simulate N = 2^20 ≈ 1 million values from Poisson(λ=100). The true mean is 100, true sd ≈ 10. We want to find the minimum N where se ≤ 0.05.

```r
set.seed(1)
x <- rpois(n = 2^20, lambda = 100)
# Simulate a large dataset once — then take growing subsets

N      <- 2
result <- NULL

while (TRUE) {
  stats  <- meanVarSdSe(x[1:N])
  result <- rbind(result, c(N = N, stats))
  
  if (stats["se"] <= 0.05) break   # stop when se small enough
  N <- N * 2                        # double N each step
}

result   # matrix: each row is one N value
```

**How it works:**
- Start with just the first 2 observations.
- Compute mean, var, sd, se for that subset.
- Append a row to `result`.
- If se ≤ 0.05, stop. Otherwise double N and repeat.

**Expected output** — something like:

| N | mean | var | sd | se |
|---|------|-----|----|----|
| 2 | ~100 | ~? | ~? | ~7 |
| 4 | ~100 | ~? | ~? | ~5 |
| … | … | … | … | … |
| ~40000 | ~100 | ~100 | ~10 | 0.050 |

The standard deviation stays near 10 (true value for Poisson(100)); se = 10/√N ≈ 0.05 when N ≈ 40000.

---

## Part 6: Checking the √N Law Empirically

**Exercise 2.3 — Plot and verify:**

```r
# result is a matrix with columns N, mean, var, sd, se
N_vals <- result[, "N"]
se_vals <- result[, "se"]

# Log-log scatter plot
plot(N_vals, se_vals,
     log  = "xy",         # both axes on log scale
     xlab = "N",
     ylab = "SE",
     main = "√N law: SE vs N")

# Fit linear regression on log scale
# log(se) = b0 + b1 * log(N)
# Expect b1 ≈ -0.5 (the √N law)
lm_check <- lm(log(se_vals) ~ log(N_vals))
coef(lm_check)   # slope should be ≈ -0.5
abline(lm_check, col = "blue")
```

**Why log-log?** The √N law is a power law: se = c · N^(−0.5). Taking logs: log(se) = log(c) − 0.5·log(N). This is a straight line on a log-log plot with slope **−0.5**.

> **Fraud analogy:** This is exactly why A/B tests need "enough" samples — you're waiting for se to drop below a significance threshold. The √N law tells you: 4× more data = 2× better precision.

---

## Part 7: What Breaks in Exercise 2.4

**Lower the threshold to se ≤ 0.001:**

```r
N      <- 2
result <- NULL

while (TRUE) {
  stats  <- meanVarSdSe(x[1:N])
  result <- rbind(result, c(N = N, stats))
  
  if (stats["se"] <= 0.001) break
  N <- N * 2
}
```

**What happens:** To get se ≤ 0.001 with sd ≈ 10, we need N ≥ (10/0.001)² = 10,000,000. But `x` only has 2^20 ≈ 1,048,576 observations. The loop tries `x[1:N]` with N > length(x) — R won't error (it returns NAs for out-of-bounds indices), but the loop runs forever.

**Fix pattern:** Add a safety guard:
```r
if (N > length(x)) {
  warning("N exceeded dataset size — se target unreachable")
  break
}
```

---

## Part 8: S3 Methods

R's most common object system is **S3**. The idea: a single function name (`print`, `summary`, `plot`) behaves differently depending on the **class** of the object you pass it.

**Example:**
```r
x <- c(1, 2, 3)
m <- lm(y ~ x, data = data.frame(x = 1:5, y = c(2,4,3,6,5)))
t <- table(c("a","b","a","c","b","b"))

class(x)    # "numeric"
class(m)    # "lm"
class(t)    # "table"

summary(x)  # min/quartiles/max
summary(m)  # regression output with p-values
summary(t)  # frequency table
```

**How dispatch works:**

When you call `summary(obj)`, R:
1. Looks at `class(obj)` → e.g. `"lm"`
2. Searches for a function named `summary.lm`
3. If found, calls that; if not, falls back to `summary.default`

```r
methods(summary)   # lists all summary.* methods R knows about
methods(print)     # lots of them
```

**Writing your own S3 method:**
```r
# Define a constructor
make_risk_score <- function(score, model) {
  obj <- list(score = score, model = model)
  class(obj) <- "RiskScore"
  obj
}

# Define a print method for class RiskScore
print.RiskScore <- function(x, ...) {
  cat("Risk Score:", round(x$score, 3), "\n")
  cat("Model:", x$model, "\n")
}

rs <- make_risk_score(0.847, "gradient_boost")
print(rs)   # → "Risk Score: 0.847  Model: gradient_boost"
rs          # also calls print.RiskScore automatically
```

---

## Part 9: Matrices and Arrays

### Creating Matrices

```r
# matrix(data, nrow, ncol) — fills by COLUMN by default
M <- matrix(1:12, nrow = 3, ncol = 4)
M
#      [,1] [,2] [,3] [,4]
# [1,]    1    4    7   10
# [2,]    2    5    8   11
# [3,]    3    6    9   12

# Fill by row instead
M2 <- matrix(1:12, nrow = 3, byrow = TRUE)

dim(M)    # c(3, 4) — 3 rows, 4 columns
nrow(M)   # 3
ncol(M)   # 4
```

### Subsetting Matrices

```r
M[1, ]        # row 1 → vector: 1 4 7 10
M[, 2]        # col 2 → vector: 4 5 6
M[2, 3]       # single element: 8
M[1:2, 3:4]   # submatrix (rows 1-2, cols 3-4)
```

### Arrays (3D and beyond)

```r
A <- array(1:24, dim = c(2, 3, 4))   # 2×3×4
dim(A)        # c(2, 3, 4)
A[1, 2, 3]   # element at position [row=1, col=2, layer=3] → 15
```

---

## Part 10: `drop = FALSE` — Preserving Dimensions

**The problem:** When you extract a single row or column, R **drops** it to a 1D vector by default:

```r
M <- matrix(1:12, nrow = 3, ncol = 4)

M[1, ]         # → vector c(1, 4, 7, 10)  — class: "integer", no matrix
class(M[1, ])  # "integer" — dimension DROPPED
```

**The fix:** `drop = FALSE` keeps the matrix structure:

```r
M[1, , drop = FALSE]    # → 1×4 matrix (still a matrix)
class(M[1, , drop = FALSE])  # "matrix" "array"
```

**When this matters:**
```r
# Function that needs matrix input
apply_to_rows <- function(x) {
  apply(x, 1, sum)   # apply expects a matrix, not a vector
}

apply_to_rows(M[1:2, ])              # fine — 2×4 matrix
apply_to_rows(M[1, , drop = FALSE])  # fine — 1×4 matrix
apply_to_rows(M[1, ])                # apply still works, but can break other functions
```

> **Rule:** In functions that may receive a single-row/column result, always use `drop = FALSE` so the result stays a matrix.

---

## Part 11: `apply` — Applying Functions Over Rows or Columns

```r
M <- matrix(1:12, nrow = 3, ncol = 4)

apply(M, 1, sum)    # margin=1 → apply FUN to each ROW → c(22, 26, 30)
apply(M, 2, sum)    # margin=2 → apply FUN to each COL → c(6, 15, 24, 33)
apply(M, 1, mean)   # row means
apply(M, 2, sd)     # column standard deviations
```

**Memory trick:**

| margin | direction | analogy |
|--------|-----------|---------|
| 1 | across columns (one row at a time) | "row-wise" |
| 2 | across rows (one column at a time) | "column-wise" |

> **Fraud use-case:** `apply(fraud_matrix, 2, sum)` gives you the total fraud events per feature column.

---

## Part 12: `lapply` and `sapply` — Applying Over Lists

**`lapply`** (list apply): applies a function to each element of a list; always returns a list.

```r
L <- list(a = 1:5, b = 10:20, c = c(1, 4, 9, 16))

lapply(L, mean)
# $a: 3
# $b: 15
# $c: 7.5
# (returns a LIST)
```

**`sapply`** (simplified apply): same as `lapply` but simplifies to a vector or matrix when possible.

```r
sapply(L, mean)
#    a    b    c
#  3.0 15.0  7.5
# (returns a named VECTOR)

sapply(L, length)
#  a  b  c
#  5 11  4
```

**When to use which:**

| Function | Returns | Use when |
|----------|---------|----------|
| `lapply` | Always a list | Results are different types/lengths |
| `sapply` | Simplified (vector/matrix) | Results are same type and length |

---

## Part 13: `mapply` — Multi-Argument Apply

**`mapply`** applies a function element-wise across multiple vectors. Think of it as "parallel lapply".

```r
# mapply(FUN, arg1, arg2, ...)
mapply(function(x, y) x^y, x = 1:4, y = 4:1)
# 1^4, 2^3, 3^2, 4^1 = 1, 8, 9, 4

# Useful for paired operations
sellers  <- c("alice", "bob", "carol")
scores   <- c(0.8, 0.3, 0.9)
mapply(function(s, r) paste(s, "risk:", r), sellers, scores)
# "alice risk: 0.8"  "bob risk: 0.3"  "carol risk: 0.9"
```

**Apply family summary:**

| Function | Input | Returns | Multiple args? |
|----------|-------|---------|---------------|
| `apply` | matrix | vector/matrix | No (single FUN) |
| `lapply` | list/vector | list | No |
| `sapply` | list/vector | simplified | No |
| `mapply` | multiple vectors | simplified | Yes |

---

## Part 14: Reading Data into R

### `read.csv()` — Comma-Separated Files

```r
df <- read.csv("data.csv")
# or with explicit options:
df <- read.csv("data.csv",
               header    = TRUE,    # first row is column names (default TRUE)
               sep       = ",",     # separator (default ",")
               dec       = ".",     # decimal point (default ".")
               stringsAsFactors = FALSE)  # keep strings as character, not factor
```

### `read.table()` — General Delimited Files

```r
df <- read.table("data.txt",
                 header = TRUE,
                 sep    = "\t")   # tab-separated
```

### After Reading: Always Check

```r
head(df)       # first 6 rows — spot-check the data loaded correctly
str(df)        # structure: column names, types, first few values
dim(df)        # rows × columns
names(df)      # column names
summary(df)    # min/max/mean per column — spot outliers immediately
```

**Common issues:**

| Symptom | Likely cause | Fix |
|---------|-------------|-----|
| All columns as one | Wrong separator | Set `sep = ";"` or `sep = "\t"` |
| Numbers read as character | Decimal comma | Set `dec = ","` |
| Extra empty columns | Trailing delimiter | Check the raw file |
| Factors instead of strings | Default R < 4.0 behavior | Set `stringsAsFactors = FALSE` |

### Setting the Working Directory

```r
getwd()          # check where R is looking
setwd("/path/")  # change it
# Or place your file in the current working directory (shown by getwd())
```

---

## Part 15: Key Concepts Summary

| Concept | Code | What it does |
|---------|------|-------------|
| for loop | `for (i in 1:n) { }` | Iterate over known sequence |
| while loop | `while (cond) { }` | Iterate until condition fails |
| if-else | `if (cond) { } else { }` | Branch on condition |
| Default arg | `f <- function(x, n=NULL)` | Optional parameter |
| Check null | `is.null(n)` / `!is.null(n)` | Test if argument was given |
| Named vector | `c(mean=m, sd=s)` | Index by name: `result["sd"]` |
| Pass-through | `function(x, ...)` → `mean(x, ...)` | Forward extra args |
| S3 dispatch | `class(obj)` → `fn.class` | Polymorphic functions |
| List methods | `methods(summary)` | See all S3 methods for a generic |
| Matrix creation | `matrix(data, nrow, ncol)` | 2D array, fills by column |
| Matrix subset | `M[row, col]` | Single element or submatrix |
| Preserve dim | `M[1, , drop=FALSE]` | Keep as 1×n matrix not vector |
| Row apply | `apply(M, 1, FUN)` | Apply FUN to each row |
| Col apply | `apply(M, 2, FUN)` | Apply FUN to each column |
| List → list | `lapply(L, FUN)` | Returns a list |
| List → vector | `sapply(L, FUN)` | Simplifies if possible |
| Multi-arg | `mapply(FUN, x, y)` | Parallel element-wise |
| Read CSV | `read.csv("file.csv")` | Load data frame from file |
| Check data | `head()`, `str()`, `dim()` | Sanity-check after loading |

---

## Part 16: Exam Prep Checklist

For the Dec 9 prerequisite and Feb 3 exam — things from this week you need to be comfortable with:

- [ ] Write a `for` loop from scratch (accumulate a sum)
- [ ] Write a `while` loop with a convergence condition
- [ ] Write a function with default arguments and `if`-`else` branching
- [ ] Use `is.null()` to check whether an optional argument was provided
- [ ] Understand what `...` does in a function signature
- [ ] Explain what `sum(!is.na(x))` computes
- [ ] Create a matrix with `matrix()` and subset rows/columns
- [ ] Explain what `drop = FALSE` does and when you need it
- [ ] Distinguish `apply`, `lapply`, `sapply`, `mapply`
- [ ] Read a CSV and immediately check it with `head()`, `str()`, `dim()`
- [ ] Explain S3 dispatch: how does R know which `summary()` to call?
