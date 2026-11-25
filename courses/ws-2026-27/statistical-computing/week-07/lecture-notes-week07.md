# Statistical Computing — Week 7: Lists, *apply, and Simulations

**Course:** Statistical Computing | **Lecturer:** Prof. Dr. Ulrike Grömping  
**Date:** 2026-11-18 (Week 7)  
**Note:** No lecture this week — Hochschultag. Exercise 08 only.  
**Exercise covered:** Exercise 08 (Lists, *apply and simulations)

---

## Part 1: Generic vs Atomic Vectors

**Atomic vector:** all elements are the same type. R coerces if you mix types.

```r
c(1, 2, 3)          # numeric
c("a", "b")         # character
c(TRUE, FALSE)      # logical
# Mixing forces coercion: c(1, "a") → character "1" "a"
```

**Generic vector (list):** elements can be any type — even other lists.

```r
aList <- list(
  aCharacter = "a",
  aNumber    = 1,
  aFactor    = factor(c("a", "b", "c"), levels = c("c", "a", "b")),
  aDataFrame = data.frame(
    aCharacter = rep("a", 3),
    aNumber    = rep(1, 3),
    someNumers = 1:3
  )
)
```

---

## Part 2: List Subsetting — `[[]]`, `$`, `[]`

| Expression | Returns | Class |
|------------|---------|-------|
| `aList[[1]]` | The element itself (character "a") | `"character"` |
| `aList[["aNumber"]]` | The numeric 1 | `"numeric"` |
| `aList$x` | NULL (no element named x) | `"NULL"` |
| `aList[4]` | A list with one element | `"list"` |
| `aList$aDataFrame` | The data frame | `"data.frame"` |
| `aList$aDataFrame$aCharacter[1]` | First value "a" | `"character"` |

> **Key rule:** `[[` and `$` extract — you get the element. `[` subsets — you get a list back.

---

## Part 3: `lm` Objects Are Lists

```r
# Run the lm() help page example
?lm
# Example creates lm.D9 and lm.D90

class(lm.D9)      # "lm" — it's an S3 object
is.list(lm.D9)    # TRUE — lm objects are built on lists
names(lm.D9)      # see all elements: coefficients, residuals, fitted.values, ...

# Extract residuals three ways:
residuals <- lm.D9$residuals
residuals <- lm.D9[["residuals"]]
residuals <- lm.D9[[5]]    # position 5 (check with names())

summary(residuals)
# Min.   1st Qu.  Median    Mean  3rd Qu.    Max.
# -1.0710 -0.4938  0.0685  0.0000  0.2462  1.3690
```

**Interpreting coefficients with binary coding:**

In the plant weight example: `group` has levels `ctl` (0) and `trt` (1).

```r
coef(lm.D9)
# (Intercept)   grouptreat
#    5.032        0.371
```

- **Intercept (5.032):** Predicted weight when group = 0 → mean weight of the **control group**
- **grouptreat (0.371):** Additional weight when group = 1 → mean weight of **treatment group** is 5.032 + 0.371 = 5.403

The slope on a 0/1 binary variable is just the **difference in group means**.

---

## Part 4: `apply` with Multi-Dimensional Arrays

**Setup — 5-row matrix with NAs and -Inf:**

```r
m <- matrix(c(6, 17, 625, 5, -Inf,
              100, 101, 102, 103, 104,
              5, 9, 35, 79, 1,
              NA, 246, 247, 248, 249),
            nrow = 5)
```

```r
# Row means and column sums (NAs propagate)
apply(m, 1, mean)   # NA  93.25  252.25  108.75  -Inf
apply(m, 2, sum)    # -Inf  510  129  NA

# Ignore NAs
apply(m, 1, mean, na.rm = TRUE)   # 37.00  93.25  252.25  108.75  -Inf
apply(m, 2, sum,  na.rm = TRUE)   # -Inf  510  129  990

# Ignore -Inf too: use trim argument of mean (trims extreme values)
apply(m, 1, mean, na.rm = TRUE, trim = 0.1)

# Sort each column in ascending order
apply(m, 2, sort, na.last = TRUE)
```

**Titanic — multi-margin apply:**

`Titanic` is a 4D array: **Class (4) × Sex (2) × Age (2) × Survived (2)**.

```r
# Collapse Class and Sex → result is Age × Survived table
apply(Titanic, MARGIN = c(3, 4), sum)
#        Survived
# Age     No  Yes
#   Child 52   57
#   Adult 1438 654

# Collapse Class and Age → result is Sex × Survived
apply(Titanic, MARGIN = c(2, 4), sum)
#        Survived
# Sex     No  Yes
#   Male  1364 367
#   Female 126 344
```

> When `MARGIN` is a vector, R **keeps** those dimensions and sums over all others. So `MARGIN = c(2, 4)` keeps Sex and Survived, summing over Class and Age.

---

## Part 5: `lapply` on Lists and Data Frames

```r
# Summary for each element of aList
lapply(aList, summary)
```

**Creating poisList:**

```r
set.seed(42)
poisList <- lapply(c(1, 2, 5, 10), function(lambda) rpois(10, lambda))
# or using argument matching:
poisList <- lapply(c(1, 2, 5, 10), rpois, n = 10)
```

```r
# Mean and variance of each element
lapply(poisList, mean)    # expected: 1, 2, 5, 10 (= λ)
lapply(poisList, var)     # expected: 1, 2, 5, 10 (Poisson: Var = λ)

# Extract 4th element using anonymous function
lapply(poisList, function(x) x[4])
```

**Data frame is a list:**

```r
is.list(mtcars)   # TRUE
# Each column is a list element

# Range of each column — two ways
lapply(mtcars, range)     # returns a LIST (each element: c(min, max))
sapply(mtcars, range)     # returns a 2×11 MATRIX (simplified)
```

| Function | Result type | When to use |
|----------|------------|-------------|
| `lapply` | Always list | When results have different lengths/types |
| `sapply` | Simplified (vector/matrix) | When all results are same length/type |

---

## Part 6: `mapply` — Multi-Argument Apply

```r
# 6 elements: rep("A", 6), rep("B", 5), ..., rep("F", 1)
mapply(rep, LETTERS[1:6], 6:1, SIMPLIFY = FALSE)
# $A: "A" "A" "A" "A" "A" "A"
# $B: "B" "B" "B" "B" "B"
# ...
# $F: "F"
```

> `SIMPLIFY = FALSE` forces list output. Without it, `mapply` tries to simplify — but here elements have different lengths, so it stays a list anyway.

---

## Part 7: Central Limit Theorem — Concept

The **CLT** says: the sample mean X̄ of n i.i.d. draws approaches a Normal distribution as n → ∞, regardless of the original distribution.

**For Xi ~ Uniform(1, 9):**

From the uniform distribution formula:
- µ = E(X) = (1 + 9) / 2 = **5**
- σ² = Var(X) = (9 − 1)² / 12 = 64/12 = **16/3 ≈ 5.333**

**CLT says:**

X̄ ~ N(µ, σ²/n) = N(5, 16/(3n))  as n → ∞

So for n=5: X̄ ~ N(5, 16/15) ≈ N(5, 1.067), sd ≈ 1.033  
For n=50: X̄ ~ N(5, 16/150) ≈ N(5, 0.107), sd ≈ 0.327

---

## Part 8: Simulating the CLT — Step by Step

**Part b — Simulate M=100 sample means for n=5:**

```r
set.seed(1)
M <- 100; n <- 5

# Draw M×n uniform values, store in M×n matrix
mat    <- matrix(runif(M * n, min = 1, max = 9), nrow = M, ncol = n)

# Each row = one sample of size n; take row means
xMeans <- rowMeans(mat)

# Histogram showing density (not counts)
hist(xMeans, freq = FALSE,
     main = "Density: Mean of X (sample size n = 5)",
     xlab = "mean of X")
```

**Part c — Overlay theoretical normal curve:**

```r
mu     <- 5
sigma2 <- (9 - 1)^2 / 12   # = 16/3

x <- seq(min(xMeans), max(xMeans), length.out = 1000)
lines(x, dnorm(x, mean = mu, sd = sqrt(sigma2 / n)), col = "red", lwd = 2)
```

---

## Part 9: `cltDensity()` — Reusable Function

```r
cltDensity <- function(n, M = 100) {
  set.seed(1)
  mu     <- 5
  sigma2 <- (9 - 1)^2 / 12

  mat    <- matrix(runif(M * n, min = 1, max = 9), nrow = M, ncol = n)
  xMeans <- rowMeans(mat)

  hist(xMeans,
       freq = FALSE,
       main = paste("Density: Mean of X (sample size n =", n, ")"),
       xlab = "mean of X")

  x <- seq(min(xMeans), max(xMeans), length.out = 1000)
  lines(x, dnorm(x, mean = mu, sd = sqrt(sigma2 / n)), col = "red", lwd = 2)
}

# Try different n values
cltDensity(n = 1)     # uniform shape — CLT hasn't kicked in
cltDensity(n = 5)     # starting to look bell-shaped
cltDensity(n = 50)    # very close to normal
cltDensity(n = 1000)  # nearly perfect bell curve
```

---

## Part 10: `cltDistrFun()` — Empirical vs Theoretical CDF

```r
cltDistrFun <- function(n, M = 100) {
  set.seed(1)
  mu     <- 5
  sigma2 <- (9 - 1)^2 / 12

  mat    <- matrix(runif(M * n, min = 1, max = 9), nrow = M, ncol = n)
  xMeans <- rowMeans(mat)

  # Empirical CDF (dots)
  plot(ecdf(xMeans),
       main = paste("Distribution: Mean of X (sample size n =", n, ")"),
       xlab = "mean of X",
       ylab = "Fn(x)")

  # Theoretical CDF (smooth red curve)
  x <- seq(min(xMeans), max(xMeans), length.out = 1000)
  lines(x, pnorm(x, mean = mu, sd = sqrt(sigma2 / n)), col = "red", lwd = 2)
}

cltDistrFun(n = 50)
# Empirical dots should hug the theoretical red curve closely at n=50
```

**New R functions used:**

| Function | What it does |
|----------|-------------|
| `runif(n, min, max)` | n uniform random values in [min, max] |
| `rowMeans(matrix)` | Mean of each row (faster than `apply(M, 1, mean)`) |
| `dnorm(x, mean, sd)` | Normal density at x |
| `pnorm(x, mean, sd)` | Normal CDF (cumulative probability) at x |
| `ecdf(x)` | Empirical cumulative distribution function object |
| `lines(x, y)` | Add a line to an existing plot |
| `paste(...)` | Concatenate strings into one (adds spaces by default) |
| `seq(from, to, length.out)` | Regular sequence of given length |

---

## Part 11: Key Concepts Summary

| Concept | Code | Notes |
|---------|------|-------|
| Create list | `list(a = 1, b = "x")` | Elements can be any type |
| Extract element | `L[[i]]` or `L$name` | Returns the element itself |
| Subset to list | `L[i]` | Returns a 1-element list |
| lm as list | `lm.D9$residuals` | lm objects store everything in a list |
| Binary x in lm | slope = difference in group means | Intercept = mean of reference group |
| apply multi-margin | `apply(arr, c(2,4), sum)` | Keeps those dims, sums over rest |
| lapply | `lapply(L, FUN)` | Always returns list |
| sapply | `sapply(L, FUN)` | Simplifies if possible |
| mapply | `mapply(rep, LETTERS[1:6], 6:1)` | Parallel multi-arg apply |
| CLT for Uniform(1,9) | X̄ ~ N(5, 16/(3n)) | µ=5, σ²=16/3 |
| Simulate sample means | `rowMeans(matrix(runif(...), M, n))` | M rows × n cols |
| Plot density + theory | `hist(freq=FALSE)` + `lines(dnorm)` | Red curve overlay |
| Plot CDF + theory | `plot(ecdf(x))` + `lines(pnorm)` | Dots vs smooth curve |
