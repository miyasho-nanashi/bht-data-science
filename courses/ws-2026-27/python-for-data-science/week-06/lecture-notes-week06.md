# Python for Data Science — Week 6 Lecture Notes
**Course:** Python for Data Science  
**Lecturer:** Felix Biessmann  
**Date:** Wednesday, November 11, 2026  
**Topic:** Pandas — Tabular Data in Python

---

## 1. What is Pandas?

**Pandas** is the core Python library for working with tabular (spreadsheet-style) data. The name comes from *panel data* — a term from econometrics for structured datasets that track entities over time.

Created by Wes McKinney in 2008 while at hedge fund AQR Capital. Open-sourced and widely adopted — now the standard for data science and analytics in Python.

```python
import pandas as pd
```

**Why pandas over NumPy?**  
NumPy is great for homogeneous numerical arrays, but real-world data is messy: mixed types (strings, ints, floats), missing values, row/column labels. Pandas wraps NumPy with labeled axes, missing-value handling, and database-style operations.

Fraud/risk example: a seller risk table has seller IDs (string), transaction counts (int), fraud rate (float), account age (int), and status (string). NumPy can't hold all those in one array — pandas can.

---

## 2. Pandas Data Structures

Pandas has two primary data structures:

| Structure | Dimensions | Analogy |
|---|---|---|
| **Series** | 1D | A labeled column or list |
| **DataFrame** | 2D | A spreadsheet / SQL table |

A DataFrame is a collection of Series that share the same index — think of each column as a Series.

---

## 3. The Pandas Series

A `Series` is a 1D array with an associated **index** (labels).

```python
import pandas as pd

s = pd.Series([10, 20, 30, 40])
# 0    10
# 1    20
# 2    30
# 3    40
# dtype: int64
```

Key attributes:
```python
s.values    # numpy array: [10 20 30 40]
s.index     # RangeIndex(start=0, stop=4, step=1)
s.dtype     # dtype('int64')
```

The left column is the **index** (labels), the right column is the **values**.

---

## 4. Creating a Series

### 4.1 From a list (default integer index)

```python
s = pd.Series([2, 5, 9, 1])
```

### 4.2 From a list with custom index

```python
s = pd.Series(['a', 'b', 'c'], index=[1, 3, 5])
# 1    a
# 3    b
# 5    c
```

### 4.3 From a dict (keys become the index)

```python
# Berlin district populations (approximate)
population = pd.Series({
    'Mitte': 384_000,
    'Friedrichshain-Kreuzberg': 290_000,
    'Pankow': 410_000,
    'Charlottenburg-Wilmersdorf': 340_000,
})
```

### 4.4 From a scalar (broadcasted to all index positions)

```python
s = pd.Series(0, index=['a', 'b', 'c'])
# a    0
# b    0
# c    0
```

---

## 5. Why Labeled Indices Matter

With a labeled index, operations **align automatically on labels** — not on position. This prevents silent data-alignment bugs.

```python
fruits_mon = pd.Series({'apple': 100, 'banana': 80,  'cherry': 50})
fruits_tue = pd.Series({'apple': 90,  'cherry': 60,  'date': 30})

fruits_mon + fruits_tue
# apple     190.0
# banana      NaN   ← banana not in fruits_tue → missing
# cherry    110.0
# date        NaN   ← date not in fruits_mon → missing
```

NumPy would silently add by position — giving wrong results if the arrays have different lengths or orders. Pandas aligns by label, then marks mismatches as `NaN` so you can see the problem.

Fraud/risk example: joining feature vectors for two different batches of sellers — if seller IDs don't match up, pandas surfaces the gaps with NaN instead of silently corrupting your scores.

---

## 6. Indexing a Series

There are three flavors of indexing:

### 6.1 `loc` — explicit label-based

Always uses the **label** in the index, regardless of what type or value the labels are.

```python
data = pd.Series(['a', 'b', 'c'], index=[1, 3, 5])
data.loc[1]   # 'a'  — the element with label 1
data.loc[3]   # 'b'
```

### 6.2 `iloc` — integer-position-based

Always uses the **integer position** (0, 1, 2 …), like a plain list.

```python
data = pd.Series(['a', 'b', 'c'], index=[1, 3, 5])
data.iloc[0]  # 'a'  — position 0, regardless of label
data.iloc[1]  # 'b'  — position 1
```

### 6.3 Plain bracket `[ ]` — ambiguous, avoid

When index labels are integers, `s[1]` uses label 1 (like `loc`), which can be confusing. When index labels are strings, `s['key']` uses the label. This inconsistency is why:

> **Rule:** always use `loc` or `iloc` explicitly to avoid surprises.

```python
data = pd.Series(['a', 'b', 'c'], index=[1, 3, 5])
data[1]    # 'a'  — same as loc[1] here, but DON'T rely on this
data[0]    # KeyError! — 0 is not a label in this index
```

---

## 7. Boolean Indexing on Series

Filter elements by a condition, just like NumPy:

```python
s = pd.Series([2, 5, 9, 1])
s[s > 3]
# 1    5
# 2    9

# Chain with aggregation
s[s > 3].mean()   # 7.0

import numpy as np
np.mean(s[s > 3])  # 7.0  — also works
```

Fraud/risk example:
```python
seller_scores = pd.Series({
    'seller_A': 0.1,
    'seller_B': 0.85,
    'seller_C': 0.4,
    'seller_D': 0.92,
})

# Flag high-risk sellers
seller_scores[seller_scores > 0.7]
# seller_B    0.85
# seller_D    0.92
```

---

## 8. Fancy Indexing on Series

Select multiple elements by passing a list of labels:

```python
s = pd.Series([10, 20, 30, 40], index=['a', 'b', 'c', 'd'])

s[['a', 'c']]
# a    10
# c    30
```

---

## 9. Operations on Series

Arithmetic, aggregation, and comparison all work element-wise:

```python
s = pd.Series([1, 2, 3, 4])

s + 10         # [11 12 13 14]
s * 2          # [2 4 6 8]
s ** 2         # [1 4 9 16]
s.sum()        # 10
s.mean()       # 2.5
s.max()        # 4
s.min()        # 1
s.std()        # standard deviation
s.describe()   # count, mean, std, min, 25%, 50%, 75%, max
```

---

## 10. Applying Arbitrary Functions

### 10.1 `.apply()` — apply any Python function

```python
s = pd.Series([1, 4, 9, 16])
s.apply(lambda x: x ** 0.5)   # [1.0, 2.0, 3.0, 4.0]
```

`.apply()` runs a Python function on each element. Flexible but **slow** — Python overhead on every element.

### 10.2 Vectorized operations — always prefer these

For math, use built-in pandas/NumPy operations instead:

```python
import numpy as np
np.sqrt(s)   # Same result — ~200x faster
```

**Speed comparison:**

| Method | Relative speed |
|---|---|
| NumPy ufunc / vectorized | 1× (fastest) |
| `.apply()` with lambda | ~200× slower |
| Python for-loop | ~2000× slower |

> **Rule:** Use `.apply()` only when no vectorized alternative exists (e.g., complex multi-condition logic). For anything numeric, use NumPy operations.

---

## 11. Missing Values

Real-world data has gaps. Pandas uses `NaN` (Not a Number) or `None` to represent missing values.

### 11.1 Detecting missing values

```python
a = pd.Series([1, None, 17, None, -19])

a.isnull()    # [False, True, False, True, False]
a.notnull()   # [True, False, True, False, True]
```

### 11.2 Dropping missing values

```python
a.dropna()    # removes all NaN rows
# 0     1.0
# 2    17.0
# 4   -19.0
```

### 11.3 Filling missing values

```python
a.fillna(0)         # replace NaN with 0
a.fillna(a.mean())  # replace NaN with column mean
a.ffill()           # forward-fill: propagate last valid value
a.bfill()           # back-fill: use next valid value
```

### 11.4 Computing statistics on non-null values

```python
a = pd.Series([1, None, 17, None, -19])

a.median()              # 1.0  — pandas skips NaN by default
a[~a.isnull()].median() # 1.0  — explicit: filter, then compute
a.dropna().median()     # 1.0  — same via dropna

# All three are equivalent — pandas aggregation methods skip NaN
```

Fraud/risk example: seller features often have missing values (no transactions yet, new account). `fillna(0)` or `fillna(median)` are common imputation strategies before model training.

---

## 12. The Pandas DataFrame

A `DataFrame` is a 2D table with labeled rows (**index**) and labeled columns. Each column is a `Series` sharing the same index.

```
           age  score   status
seller_A    3   0.10    low
seller_B    1   0.85    high
seller_C    5   0.40    medium
```

Key attributes:
```python
df.shape      # (3, 3) — rows, columns
df.columns    # Index(['age', 'score', 'status'])
df.index      # row labels
df.dtypes     # dtype per column
df.describe() # summary stats for numeric columns
```

---

## 13. Creating a DataFrame

### 13.1 From a NumPy array

```python
import numpy as np

data = np.random.randint(0, 100, (3, 2))
df = pd.DataFrame(data, columns=['feature_1', 'feature_2'])
```

### 13.2 From a dict of lists (most common)

```python
df = pd.DataFrame({
    'seller_id': ['A', 'B', 'C'],
    'account_age': [3, 1, 5],
    'fraud_rate': [0.01, 0.42, 0.08],
})
```

### 13.3 From a CSV file

```python
df = pd.read_csv('sellers.csv')
df = pd.read_csv('sellers.csv', index_col=0)         # first column as index
df = pd.read_csv('sellers.csv', usecols=['id','age']) # only certain columns
```

### 13.4 From HTML (scraping tables)

```python
# Read first table from a Wikipedia page (or any HTML with <table>)
tables = pd.read_html('https://en.wikipedia.org/wiki/Berlin')
df = tables[0]   # first table found on page
```

### 13.5 Writing out

```python
df.to_csv('output.csv', index=False)
df.to_json('output.json')
```

---

## 14. Accessing Values in a DataFrame

### 14.1 Select a column → returns a Series

```python
df['score']        # Series for column 'score'
df[['score', 'age']]  # sub-DataFrame with two columns
```

### 14.2 Select rows + columns with `loc`

```python
df.loc['seller_A']            # row by label
df.loc['seller_A', 'score']   # single cell by row/col label
df.loc[:, 'score']            # all rows, one column
df.loc['seller_A':'seller_C'] # row range (inclusive at both ends)
```

### 14.3 Select rows + columns with `iloc`

```python
df.iloc[0]            # first row (by position)
df.iloc[0, 1]         # row 0, column 1
df.iloc[:, 1]         # all rows, column at position 1
df.iloc[0:2, 0:2]     # top-left 2x2 block
```

### 14.4 Boolean row filtering

```python
df[df['fraud_rate'] > 0.1]              # rows where fraud_rate > 0.1
df[df['status'] == 'high']              # rows matching a category
df[(df['age'] > 2) & (df['score'] > 0.3)]  # multiple conditions with &
```

---

## 15. Operations on DataFrames

### 15.1 Adding computed columns

```python
df['risk_score'] = df['fraud_rate'] * 100   # scale to 0–100
df['high_risk'] = df['fraud_rate'] > 0.3    # boolean flag
```

### 15.2 Sorting

```python
df.sort_values('fraud_rate')                 # ascending (default)
df.sort_values('fraud_rate', ascending=False) # highest risk first
df.sort_values(['status', 'age'])            # multi-column sort
```

---

## 16. Database-style Joins

`pd.merge()` combines two DataFrames by matching values in a key column — equivalent to SQL `JOIN`.

### 16.1 Inner join (default) — keep only rows that match in both

```python
sellers = pd.DataFrame({
    'seller_id': ['A', 'B', 'C'],
    'fraud_rate': [0.01, 0.42, 0.08],
})
accounts = pd.DataFrame({
    'seller_id': ['A', 'B', 'D'],
    'account_age': [3, 1, 7],
})

pd.merge(sellers, accounts, on='seller_id')
#   seller_id  fraud_rate  account_age
# 0         A        0.01            3
# 1         B        0.42            1
# Note: C (no account) and D (no fraud record) are dropped
```

### 16.2 Outer join — keep all rows, fill gaps with NaN

```python
pd.merge(sellers, accounts, on='seller_id', how='outer')
#   seller_id  fraud_rate  account_age
# 0         A        0.01          3.0
# 1         B        0.42          1.0
# 2         C        0.08          NaN  ← C has no account match
# 3         D         NaN          7.0  ← D has no fraud record
```

| `how=` | Keeps |
|---|---|
| `'inner'` (default) | Rows with a match in **both** tables |
| `'outer'` | All rows from **both** tables |
| `'left'` | All rows from **left** table, NaN where no right match |
| `'right'` | All rows from **right** table, NaN where no left match |

Fraud/risk example: joining seller profile data (from one system) with transaction features (from another) — inner join gives you only sellers with both datasets complete; outer join preserves all and flags gaps.

---

## 17. Concatenation

`pd.concat()` stacks DataFrames (or Series) together — no key matching, just stack.

### 17.1 Vertical (axis=0, default) — add more rows

```python
df_jan = pd.DataFrame({'seller': ['A', 'B'], 'sales': [100, 200]})
df_feb = pd.DataFrame({'seller': ['C', 'D'], 'sales': [150, 180]})

pd.concat([df_jan, df_feb])            # append Feb after Jan
pd.concat([df_jan, df_feb], ignore_index=True)  # reset integer index
```

### 17.2 Horizontal (axis=1) — add more columns

```python
s1 = pd.Series([1, 2, 3], name='feature_a')
s2 = pd.Series([4, 5, 6], name='feature_b')

pd.concat([s1, s2], axis=1)
#    feature_a  feature_b
# 0          1          4
# 1          2          5
# 2          3          6
```

**merge vs concat:**

| | `pd.merge()` | `pd.concat()` |
|---|---|---|
| Aligns by | Matching key column values | Position (or index) |
| Use for | SQL-style joins with a foreign key | Stacking data with the same structure |

---

## 18. GroupBy — Split–Apply–Combine

GroupBy implements the **split–apply–combine** pattern:

1. **Split** the DataFrame into groups by one (or more) column values
2. **Apply** an aggregation or transformation to each group
3. **Combine** results back into a single DataFrame

```python
df = pd.DataFrame({
    'key':  ['A', 'B', 'A', 'B', 'A'],
    'data': [2, 4, 6, 8, 10],
})

df.groupby('key').mean()
#       data
# key
# A      6.0
# B      6.0
```

### 18.1 Groupby + select column (four equivalent ways)

For the same DataFrame above, all four return the grouped mean for `data`:

```python
df.groupby('key').mean()['data']       # ✓ groupby → mean all → select col
df.groupby('key').mean()               # ✓ includes data column
df.groupby('key')['data'].mean()       # ✓ select col → mean (fastest)

# df['data'].groupby('key').mean()     # ✗ KeyError — 'key' not in Series
```

> **Rule:** `df.groupby('key')['col'].mean()` is the clearest pattern.

### 18.2 Common aggregation functions

```python
grouped = df.groupby('key')['data']

grouped.mean()
grouped.max()
grouped.min()
grouped.sum()
grouped.count()
grouped.std()
grouped.quantile(0.75)       # 75th percentile per group
grouped.agg(['mean', 'max']) # multiple aggregations at once
```

### 18.3 GroupBy with multiple columns

```python
df.groupby(['region', 'status']).mean()
```

### 18.4 Real-world example — Berlin first names

```python
# Load dataset: one row per year/name/gender/district
names = pd.read_csv('berlin_names.csv')

# Most popular name per year
names.groupby('year')['count'].idxmax()

# Average count per gender
names.groupby('gender')['count'].mean()
```

Fraud/risk example: at eBay, grouping sellers by risk tier (low/medium/high) and computing mean underpricing rate per tier — if high-risk sellers underprice by 40% on average versus 5% for low-risk, that's a strong feature signal.

```python
sellers.groupby('risk_tier')['underpricing_pct'].mean()
# risk_tier
# low       0.05
# medium    0.18
# high      0.42
```

---

## 19. Summary Table — Key Operations

| Task | Code |
|---|---|
| Create Series | `pd.Series([1,2,3])` or `pd.Series({'a':1})` |
| Create DataFrame | `pd.DataFrame({'col1':[1,2],'col2':[3,4]})` |
| Read CSV | `pd.read_csv('file.csv')` |
| Select column | `df['col']` or `df[['c1','c2']]` |
| Row by label | `df.loc['label']` |
| Row by position | `df.iloc[0]` |
| Boolean filter | `df[df['col'] > val]` |
| Add column | `df['new'] = df['a'] + df['b']` |
| Sort | `df.sort_values('col', ascending=False)` |
| Drop NaN | `df.dropna()` |
| Fill NaN | `df.fillna(0)` |
| Inner join | `pd.merge(df1, df2, on='key')` |
| Stack rows | `pd.concat([df1, df2])` |
| Stack cols | `pd.concat([df1, df2], axis=1)` |
| GroupBy + agg | `df.groupby('key')['col'].mean()` |

---

## 20. Quick Quiz

**Q1.** You have `data = pd.Series(['a','b','c'], index=[1,3,5])`. What does `data[0]` do?  
**A:** Raises a `KeyError` — 0 is not in the index labels. Use `data.iloc[0]` for position-based access.

**Q2.** `s = pd.Series([2,5,9,1])`. Which of these returns the mean of elements > 3?  
- `s[s>3].mean()`  
- `np.mean(s[s>3])`  

**A:** Both work and return `7.0`.

**Q3.** `a = pd.Series([1, None, 17, None, -19])`. Which returns the median of non-null values?  
- `a.median()`  
- `a[~a.isnull()].median()`  
- `a.dropna().median()`  

**A:** All three return `1.0` — pandas aggregation methods skip NaN by default.

**Q4.** Which of these computes the mean of `data` after grouping by `key`?  
```python
df.groupby('key').mean()['data']   # (a)
df['data'].groupby('key').mean()   # (b)
df.groupby('key')['data'].mean()   # (c)
df.groupby('key').mean()           # (d)
```  
**A:** (a), (c), and (d) all work. (b) raises a `KeyError` — the `key` column is not in the Series.

**Q5.** What is the difference between `pd.merge()` and `pd.concat()`?  
**A:** `merge` aligns by matching key column values (like a SQL JOIN). `concat` just stacks DataFrames by position — no matching, just append rows or columns.

**Q6.** Why is `.apply(lambda x: np.sqrt(x))` slower than `np.sqrt(s)`?  
**A:** `.apply()` calls a Python function element-by-element, paying Python interpreter overhead on every element. `np.sqrt(s)` runs a compiled C loop over all elements at once — roughly 200× faster for large arrays.
