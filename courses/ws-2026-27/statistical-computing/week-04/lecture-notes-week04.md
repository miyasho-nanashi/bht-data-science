# Statistical Computing — Week 4: Summary Statistics, Boxplots & Matrices

**Course:** Statistical Computing | **Lecturer:** Prof. Dr. Ulrike Grömping  
**Date:** 2026-10-28 (Week 4 — exercise session 2)  
**Exercises covered:** Exercise 03 (Summary Statistics & Boxplots) + Exercise 04 (Dispersion & Matrices)

---

## Setup: Clearing the Environment

```r
rm(list = ls(all.names = TRUE))
```

This clears **all** objects from the global environment before starting — including hidden objects starting with `.`. Good practice at the top of every script to ensure you're working with a clean slate (no leftover variables from a previous session).

---

## Part 1: The Prestige Dataset

```r
library(carData)       # load the package
data(Prestige)         # load the dataset into the workspace
?Prestige              # read the documentation
```

The Prestige dataset: 102 Canadian occupations (1971 census), with variables:
- `education` — avg years of education (continuous)
- `income` — avg income in dollars (continuous)
- `women` — % female workers (continuous)
- `prestige` — Pineo-Porter prestige score (continuous)
- `census` — Census occupational code (numeric, but actually nominal!)
- `type` — occupation type: `"bc"` (blue collar), `"wc"` (white collar), `"prof"` (professional) — categorical

```r
dim(Prestige)     # 102 rows, 6 columns
names(Prestige)   # variable names
str(Prestige)     # types + first values per column
```

---

## Part 2: Summary Statistics for Numeric Variables

### Core Functions

| Function | What it computes | Units |
|----------|-----------------|-------|
| `mean(x)` | Arithmetic mean x̄ | Same as x |
| `median(x)` | Middle value | Same as x |
| `sd(x)` | Sample standard deviation sₓ | Same as x |
| `var(x)` | Sample variance sₓ² | Units² (e.g. dollars²) |
| `quantile(x, probs=0.25)` | Specific quantile | Same as x |

> **SD vs Variance:** The standard deviation (sd) is in the same units as the data and is therefore much more interpretable. The variance is in squared units — useful mathematically but hard to interpret directly. Note: R uses the **sample** formula with n−1 in the denominator.

```r
mean(Prestige$income)
median(Prestige$income)
sd(Prestige$income)
var(Prestige$income)
sqrt(var(Prestige$income))      # same as sd() — confirms the relationship

# Specific quantiles
quantile(Prestige$income, probs = c(0.25, 0.75))  # Q1 and Q3
```

### Logical Vectors as Numbers: Clever Counting

In R, `TRUE = 1` and `FALSE = 0`. This means you can use arithmetic on logical vectors:

```r
# How many incomes are below Q1?
sum(Prestige$income < quantile(Prestige$income, probs = 0.25))
# → counts the TRUEs (each TRUE = 1)

# What proportion are below Q1?
mean(Prestige$income < quantile(Prestige$income, probs = 0.25))
# → mean of 0s and 1s = proportion of TRUEs
```

You'd expect ~25% below Q1 by definition. Slight deviation is normal with real data.

---

## Part 3: Missing Values (NA)

```r
x <- c(1:5, NA, 10:15, 100)

is.na(x)       # logical vector: TRUE where x is NA
!is.na(x)      # TRUE where x is NOT NA
x[!is.na(x)]   # remove NAs: keep only non-missing values

# Functions behave differently with NAs:
mean(x)                  # → NA (contaminated by NA)
mean(x, na.rm = TRUE)    # → ignores NA, computes mean of the rest
mean(x[!is.na(x)])       # → identical result; na.rm is just shorthand
```

> **Rule:** Any arithmetic on NA propagates NA. Always use `na.rm=TRUE` when summarising data that may have missing values. Check for NAs first with `sum(is.na(x))`.

---

## Part 4: Summarising Categorical Variables

```r
# Frequency table
table(Prestige$type)

# Mode: which category appears most often?
which.max(table(Prestige$type))

# Include NAs in the count (important — by default they're excluded!)
table(Prestige$type, useNA = "always")

# Add row/column totals
addmargins(table(Prestige$type, useNA = "always"))

# Relative frequencies
prop.table(table(Prestige$type))

# Find jobs where type is NA
row.names(Prestige)[is.na(Prestige$type)]
```

> **Gotcha:** `census` is stored as a number but is actually a nominal variable (census codes have no meaningful order or arithmetic). Computing the median of census codes gives a number but the result is meaningless.

---

## Part 5: The `summary()` Command

`summary()` is a **generic function** — it does different things depending on the object type:

```r
summary(Prestige$income)  # numeric → 6-number summary: Min/Q1/Median/Mean/Q3/Max
summary(Prestige$type)    # factor  → frequency table + NA count
summary(Prestige)         # data.frame → applies appropriate summary to each column
```

This is a great first step when exploring any new dataset.

---

## Part 6: Boxplots

### Anatomy of a Boxplot

```
                 ←—————————— whisker (upper)————————→
     outlier              ┌──────┬──────┐              • outlier
       •      ├————————————┤  IQR │      ├————————————┤   •
              ↑           └──────┴──────┘              ↑
       lower whisker     Q1    Median  Q3        upper whisker
```

- **Box:** Q1 to Q3 (the interquartile range, IQR)
- **Line:** Median
- **Whiskers:** Extend to the furthest data point within 1.5×IQR of the box
- **Points:** Observations beyond the whiskers — extreme values / outliers

### R Code

```r
# Basic boxplot
boxplot(prestige ~ type,
        data = Prestige,
        xlab = "job type",
        col  = "lightblue")
```

The `~` is a **model formula**: `prestige ~ type` means "prestige split by type".  
Read as: *"prestige depends on type"*.

```r
# Fix factor level ordering (ordinal variable: bc < wc < prof)
Prestige$type <- factor(Prestige$type, levels = c("bc", "wc", "prof"))

# varwidth=TRUE: box width proportional to group sample size
boxplot(prestige ~ type,
        data     = Prestige,
        col      = "lightblue",
        varwidth = TRUE)
```

`varwidth=TRUE` makes narrow boxes for small groups — useful when group sizes differ substantially (prevents misleading visual comparison).

### Boxplot Warnings

- Few observations → box is meaningless
- Extreme outliers can compress the boxes, making the main body hard to read
- `varwidth=TRUE` helps visualise group size differences

---

## Part 7: Dispersion — Range, IQR, Variance, SD

```r
range(Prestige$income)   # → c(min, max)
IQR(Prestige$income)     # → Q3 - Q1

var(x)    # variance: s² = (1/(n-1)) × Σ(xᵢ - x̄)²
sd(x)     # standard deviation: s = √(s²)
```

**Computing from definition:**
```r
n    <- length(Prestige$income)
xbar <- mean(Prestige$income)
s2   <- sum((Prestige$income - xbar)^2) / (n - 1)  # sample variance
s    <- sqrt(s2)                                      # sample SD
```

**Rule of thumb: IQR ≈ sd** — they're measuring similar things (spread) from different angles. Not always true, but a useful sanity check.

---

## Part 8: Histogram with Probability Density

```r
# Default: frequency on y-axis
hist(Prestige$income, breaks = 15)

# Probability density on y-axis (freq=FALSE)
hist(Prestige$income,
     freq   = FALSE,
     breaks = seq(0, 26000, 1000),
     main   = "Prestige data: Income distribution",
     xlab   = "Income in US$")
```

### What does density mean on a histogram?

When `freq=FALSE`, the y-axis shows **probability density**, not counts:

- **Total area** of all bars = 1 (it's a probability distribution)
- **Area of one bar** = relative frequency of that class = (count in class) / n
- Since all bars have the same width w: `density = relative_frequency / w`

Formula: **density = (nᵢ/n) / w**  
where nᵢ = count in class, n = total, w = class width

Example: for the modal (most common) class with 25 jobs out of 102, class width = 1000:
`density = (25/102) / 1000 = 0.0002451 ≈ 2.45 × 10⁻⁴`

---

## Part 9: Linear Transformation Effects on Statistics

For the transformation **yᵢ = a·xᵢ + b**:

| Statistic | Transformed |
|-----------|------------|
| Mean | ȳ = a·x̄ + b |
| Median | mȳ = a·mₓ + b |
| Standard deviation | sᵧ = \|a\| · sₓ |
| Variance | sᵧ² = a² · sₓ² |
| IQR | IQRᵧ = \|a\| · IQRₓ |
| Range | rangeᵧ = \|a\| · rangeₓ |

**Key insight:** adding a constant b *shifts* the distribution but does NOT change spread (sd, IQR, range). Multiplying by a *scales* everything.

**Min-max normalisation** (scale to [0, 1]):
```r
a <- 1 / (max(x) - min(x))
b <- -min(x) / (max(x) - min(x))
Prestige$income01 <- a * Prestige$income + b
range(Prestige$income01)   # → c(0, 1) ✓
```

---

## Part 10: Coefficient of Variation

**CV = sₓ / x̄** — dimensionless, relative measure of spread:

```r
cv <- function(x) sd(x) / mean(x)
cv(Prestige$income)
cv(Prestige$income01)
```

CV changes under linear transformation (because b changes the mean without changing sd). Two variables with different scales can be compared using CV.

---

## Part 11: Interpreting the Standard Deviation

The ±2sd rule (empirical rule for roughly bell-shaped data):
- **~68%** of data lies within ±1 sd of the mean
- **~95%** of data lies within ±2 sd of the mean
- **~99.7%** of data lies within ±3 sd of the mean

```r
xbar <- mean(Prestige$income)
s    <- sd(Prestige$income)

# Count values within [x̄ - 2s, x̄ + 2s]
in_range <- Prestige$income >= xbar - 2*s & Prestige$income <= xbar + 2*s
sum(in_range)            # count
mean(in_range)           # proportion → should be ~0.95
```

---

## Part 12: Empirical Cumulative Distribution Function (ECDF)

The ECDF F̂ₙ(x) = (number of observations ≤ x) / n

```r
plot(ecdf(Prestige$income))                              # default (with dots)
plot(ecdf(Prestige$income),
     do.points = FALSE,    # remove big dots at each step
     verticals = TRUE)     # draw vertical lines at jumps
```

**Reading an ECDF:**
- **Steep rise** in a region → many values there (high density)
- **Flat region** → few values there
- **Symmetric S-shape** → roughly symmetric distribution
- **Steep early, then flat** → right-skewed distribution (most values small, few large)

Income ECDF: rises steeply between 2000–10000, then shallow → **right-skewed** (most earn low, a few earn much).  
Education ECDF: roughly symmetric S-shape → **symmetric distribution**.

---

## Part 13: Matrices in R

### Creating Matrices

```r
# matrix() fills by COLUMN (default)
M <- matrix(1:6, nrow=2)
#      [,1] [,2] [,3]
# [1,]   1    3    5
# [2,]   2    4    6

# byrow=TRUE fills by ROW
M <- matrix(1:6, nrow=2, byrow=TRUE)
#      [,1] [,2] [,3]
# [1,]   1    2    3
# [2,]   4    5    6

dim(M)        # rows × columns: c(2, 3)
nrow(M)       # 2
ncol(M)       # 3
```

### Matrix Indexing: `M[row, col]`

```r
M <- matrix(1:6, nrow=2)

M[1, 3]           # row 1, col 3 → 5
M[1:2, 1]         # rows 1-2, col 1
M[2, c(1,3)]      # row 2, cols 1 and 3

M[2, ]            # entire row 2
M[, 3]            # entire column 3 (returned as a vector)

M[-2, ]           # drop row 2 (all other rows)
M[, -1]           # drop column 1 (all other columns)
```

### Matrix Arithmetic

```r
A <- matrix(1:6, nrow=2)
B <- matrix(5:10, nrow=2)
C <- matrix(5:10, nrow=3)   # 3×2 matrix

A + B       # element-wise addition (same dimensions required)
2 * A       # scalar multiplication

A * B       # element-wise multiplication (same dimensions)
A %*% C     # TRUE matrix multiplication (A is 2×3, C is 3×2 → result is 2×2)

t(A)        # transpose: rows become columns
```

**Matrix multiplication rule:** A (m×n) `%*%` C (n×p) → result is (m×p).  
The inner dimensions must match.

```r
# Matrix inverse: solve()
D <- matrix(1:4, nrow=2)
solve(D)           # D⁻¹
solve(D) %*% D     # → identity matrix (1s on diagonal, 0s elsewhere)
```

### Data Frame vs Matrix

| Feature | Matrix | Data Frame |
|---------|--------|-----------|
| Element types | All must be same type (numeric) | Columns can have mixed types |
| Access | `M[row, col]` | `df[row, col]`, `df$col`, `df[, "col"]` |
| Use for | Math operations (linear algebra) | Storing dataset with variables |
| Arithmetic | `+`, `*`, `%*%`, `t()`, `solve()` | Not designed for matrix math |

```r
# Data frame subsetting (same [.,.] notation as matrix)
data(iris)
iris[10, ]              # 10th row
iris[1:10, 4]           # first 10 rows, 4th column
iris[1:10, "Species"]   # first 10 rows, column named "Species"
iris$Species[1:10]      # same result using $
```

---

## Part 14: Written Exercise Answers

### Exercise 3.1 — Linear Transformation of Mean and Median

Formula: T_F = 1.8 × T_C + 32

Given: mean = 15.2°C, median = 14.5°C

- **Mean in Fahrenheit:** ȳ = 1.8 × 15.2 + 32 = 27.36 + 32 = **59.36°F**
- **Median in Fahrenheit:** mȳ = 1.8 × 14.5 + 32 = 26.1 + 32 = **58.1°F**

**Why don't you need the original data?**  
Because mean and median are both linear — applying a linear transformation to the summary statistic gives the same result as computing the statistic on the transformed data. The formula ȳ = a·x̄ + b holds exactly.

---

### Exercise 3.2 — Boxplot by Hand (44 student estimates)

Data (sorted, n=44):  
8, 9, **10×6**, **11×4**, **12×2**, **13×3**, **14×3**, **15×8**, **16×3**, **17×4**, 18, 18, 20, 22, 25, 27, 35, 38, 40

**Median** (average of 22nd and 23rd values):  
Position 21-28 = 15. So 22nd = 15, 23rd = 15 → **Median = 15**

**Q1** (median of lower 22 values: positions 1–22):  
11th value = 11, 12th value = 11 → **Q1 = (11+11)/2 = 11**

**Q3** (median of upper 22 values: positions 23–44):  
11th of upper half = 17, 12th = 17 → **Q3 = (17+17)/2 = 17**

**IQR = Q3 − Q1 = 17 − 11 = 6**

**Whisker boundaries:**
- Lower: Q1 − 1.5×IQR = 11 − 9 = 2 → smallest data ≥ 2 → **lower whisker = 8**
- Upper: Q3 + 1.5×IQR = 17 + 9 = 26 → largest data ≤ 26 → **upper whisker = 25**

**Outliers (beyond whiskers):** 27, 35, 38, 40

```
   8                          25    27      35    38  40
   |                           |     •       •     •   •
   ├————————┌──────┬──────┐————┤
            11    15    17
            Q1    M     Q3
```

---

### Exercise 5.1 — Matrix Arithmetic

Let A = [[3,5],[2,8]],  B = [[-2,0],[5,-1]],  C = [[5,0],[4,5]]

**A + B:**
```
[3+(-2)  5+0 ]   [1  5]
[2+5     8+(-1)] = [7  7]
```

**3B:**
```
3 × [[-2,0],[5,-1]] = [[-6,0],[15,-3]]
```

**AC** (2×2 matrix multiplication):
```
AC[1,1] = 3×5 + 5×4 = 15 + 20 = 35
AC[1,2] = 3×0 + 5×5 = 0  + 25 = 25
AC[2,1] = 2×5 + 8×4 = 10 + 32 = 42
AC[2,2] = 2×0 + 8×5 = 0  + 40 = 40

AC = [[35, 25], [42, 40]]
```

---

### Exercise 5.2 — ECDF by Hand (n=12)

Data sorted: 172, 172, 173, 174, 178, 180, 180, 181, 182, 186, 186, 196

F̂₁₂(x) = (number of observations ≤ x) / 12:

| x | Count ≤ x | F̂₁₂(x) |
|---|-----------|---------|
| 172 | 2 | 2/12 = 0.167 |
| 173 | 3 | 3/12 = 0.250 |
| 174 | 4 | 4/12 = 0.333 |
| 178 | 5 | 5/12 = 0.417 |
| 180 | 7 | 7/12 = 0.583 |
| 181 | 8 | 8/12 = 0.667 |
| 182 | 9 | 9/12 = 0.750 |
| 186 | 11 | 11/12 = 0.917 |
| 196 | 12 | 12/12 = 1.000 |

The ECDF is a step function: flat between jumps, jumps at each observed value. Size of each jump = 1/n (= 1/12) per unique observation, or k/n if k observations share that value.

---

### Exercise 5.3 — Variance Matching

| Variable | Data | Reasoning | Variance |
|----------|------|-----------|---------|
| a | 1, 1.1, ..., 1.5 | All values between 1 and 1.5 — tiny spread | **0.03** |
| b | 20, 22, ..., 40 | Values span ~20 units — moderate spread | **50.62** |
| c | −50, 20, ..., 1293 | Values span >1000 units — enormous spread | **201926.5** |

Rule: variance is the average squared deviation from the mean. If the range is large, the variance is very large (squared!).

---

### Exercise 5.4 — Descriptive Statistics by Hand

Data (n=10): 185, 148, 172, 126, 197, 198, 121, 158, 153, 142 (in mm)

**Mean:** x̄ = (185+148+172+126+197+198+121+158+153+142)/10 = 1600/10 = **160 mm**

**Variance** (squared deviations from 160):

| xᵢ | xᵢ−160 | (xᵢ−160)² |
|----|--------|----------|
| 185 | 25 | 625 |
| 148 | −12 | 144 |
| 172 | 12 | 144 |
| 126 | −34 | 1156 |
| 197 | 37 | 1369 |
| 198 | 38 | 1444 |
| 121 | −39 | 1521 |
| 158 | −2 | 4 |
| 153 | −7 | 49 |
| 142 | −18 | 324 |
| **Sum** | | **6780** |

**s² = 6780 / (10−1) = 6780/9 ≈ 753.3 mm²**

**Standard deviation: s = √753.3 ≈ 27.4 mm**

**CV = s/x̄ = 27.4/160 ≈ 0.171 = 17.1%**

Sorted: 121, 126, 142, 148, 153, 158, 172, 185, 197, 198

**Median** = average of 5th and 6th = (153 + 158)/2 = **155.5 mm**

**Q1** (median of lower 5: 121, 126, 142, 148, 153) = **142 mm**

**Q3** (median of upper 5: 158, 172, 185, 197, 198) = **185 mm**

---

### Exercise 5.5 — Linear Transformation Proofs

**a. Prove ȳ = ax̄ + b:**

ȳ = (1/n) Σᵢ yᵢ = (1/n) Σᵢ (axᵢ + b) = (1/n)(a Σᵢ xᵢ + nb) = a·(1/n)Σᵢ xᵢ + b = **ax̄ + b** ✓

**b. Prove sᵧ² = a²sₓ²:**

Start with one observation:
(yᵢ − ȳ)² = (axᵢ + b − (ax̄ + b))² = (a(xᵢ − x̄))² = a²(xᵢ − x̄)²

Sum over all i:
sᵧ² = (1/(n−1)) Σᵢ (yᵢ − ȳ)² = (1/(n−1)) Σᵢ a²(xᵢ − x̄)² = a² · (1/(n−1)) Σᵢ (xᵢ − x̄)² = **a²sₓ²** ✓

**Key takeaway:** The constant b vanishes in the variance — it shifts the distribution but doesn't change its spread.

---

### Exercise 5.6 — Match Histogram, Boxplot, ECDF

The shapes of all three visualisations must be consistent with the same underlying distribution:

| Histogram | Key shape | Boxplot | ECDF |
|-----------|-----------|---------|------|
| a — roughly uniform, many bars | Wide flat spread, symmetric | A — wide box, outliers on both sides | i — nearly linear S-shape |
| b — right-skewed, peak left | Small box low, long upper tail | B — low box, cluster of upper outliers | ii — steep rise early, flattens |
| c — long right tail, sparse | Large box, median left | C — large box, median shifted left | iii — gradually rises |
| d — bimodal or irregular | Large spread, flat box | D — large IQR | iv — two-step S-curve |
| e — right-skewed with left outlier | Box right of centre, left outlier | E — left outlier dot | v — flat at start, steep then flat |
