# Statistical Computing — Week 5: Simple Linear Regression

**Course:** Statistical Computing | **Lecturer:** Prof. Dr. Ulrike Grömping  
**Date:** 2026-11-05 (Week 5)  
**Exercise covered:** Exercise 06 (Simple Linear Regression)

---

## The Big Idea

**Simple linear regression** answers: *given x, what do we predict for y?*

It fits a straight line through data points to model how one variable (x, the **explanatory variable**) predicts another (y, the **response variable**).

**Fraud/risk analogy:** predict a seller's risk score (y) from their return rate (x). You fit a line through historical labelled sellers — slope tells you how much risk increases per 1% extra return rate.

---

## Part 1: The Regression Model

The model: **yᵢ = b₀ + b₁xᵢ + εᵢ**

| Symbol | Name | Meaning |
|--------|------|---------|
| yᵢ | Response / dependent variable | What you want to predict |
| xᵢ | Explanatory / independent variable | What you use to predict |
| b₀ | Intercept | Predicted y when x = 0 |
| b₁ | Slope | Change in y for 1-unit increase in x |
| εᵢ | Residual / error | What the line can't explain |

The fitted (predicted) value: **ŷᵢ = b̂₀ + b̂₁xᵢ**  
The residual: **eᵢ = yᵢ − ŷᵢ** (actual minus predicted)

---

## Part 2: Formulas for the Coefficients

**Slope:**

b̂₁ = cov(x, y) / var(x) = Σ(xᵢ − x̄)(yᵢ − ȳ) / Σ(xᵢ − x̄)²

**Intercept:**

b̂₀ = ȳ − b̂₁ · x̄

**Key property:** The regression line always passes through **(x̄, ȳ)** — the point of the means. This is built into the formula for b̂₀.

---

## Part 3: Calculating by Hand (Father-Son Heights, n=12)

Data: heights of fathers (x) and sons (y) in inches. Given totals:

| Quantity | Value |
|----------|-------|
| Σxᵢ | 800 |
| Σyᵢ | 811 |
| Σ(xᵢ − x̄)² | 84.70 |
| Σ(xᵢ − x̄)(yᵢ − ȳ) | 40.40 |
| n | 12 |

**x̄ = 800/12 = 66.67 inches**  
**ȳ = 811/12 = 67.58 inches**

**Variance of x:**  
sx² = Σ(xᵢ − x̄)² / (n−1) = 84.70 / 11 = **7.70 inches²**

**Covariance:**  
sxy = Σ(xᵢ − x̄)(yᵢ − ȳ) / (n−1) = 40.40 / 11 = **3.67 inches²**

**Slope:**  
b̂₁ = 3.67 / 7.70 = **0.477**

**Intercept:**  
b̂₀ = 67.58 − 0.477 × 66.67 = 67.58 − 31.80 = **35.78**

**Regression line:** ŷ = 35.78 + 0.477 · x

---

## Part 4: Fitted Values and Residuals

**First fitted value** (x₁ = 65):  
ŷ₁ = 35.78 + 0.477 × 65 = 35.78 + 31.01 = **66.79 inches**

**First residual** (y₁ = 68):  
e₁ = 68 − 66.79 = **1.21 inches**

### Key properties of residuals

1. **Σeᵢ = 0** — residuals always sum to exactly zero
2. The line passes through **(x̄, ȳ)** — verify: ŷ at x̄ = 35.78 + 0.477 × 66.67 = 67.58 = ȳ ✓

---

## Part 5: Interpreting Intercept and Slope

**Slope b̂₁ = 0.477:**  
For every 1 inch increase in father's height, the son's predicted height increases by **0.477 inches** on average.

**Intercept b̂₀ = 35.78:**  
Predicted son's height when father's height = 0. Technically meaningless here (no father is 0 inches tall) — the intercept is just an anchor for the line.

> **Rule:** Always interpret the slope. The intercept interpretation only makes sense if x = 0 is in the realistic range of the data.

**Units:**
- Intercept: **inches** (same units as y)
- Slope: **inches per inch** (y units / x units) — here dimensionless since both are in inches

---

## Part 6: Effect of Unit Change (Inches → Centimetres)

Conversion: 1 inch = 2.54 cm → yᵢ_cm = 2.54 · yᵢ_in and xᵢ_cm = 2.54 · xᵢ_in

This is a linear transformation with a = 2.54, b = 0. Using the rules from Ex03/04:

| Statistic | In inches | In centimetres |
|-----------|-----------|----------------|
| x̄ | 66.67 in | 2.54 × 66.67 = **169.33 cm** |
| ȳ | 67.58 in | 2.54 × 67.58 = **171.65 cm** |
| Variance of x | 7.70 in² | 2.54² × 7.70 = **49.68 cm²** |
| Covariance sxy | 3.67 in² | 2.54² × 3.67 = **23.68 cm²** |
| Slope b̂₁ | 0.477 | 0.477 (**unchanged** — both scaled equally) |
| Intercept b̂₀ | 35.78 in | 2.54 × 35.78 = **90.88 cm** |

**Regression line in cm:** ŷ = 90.88 + 0.477 · x

> **Key insight:** When you scale both x and y by the same factor (same units), the **slope doesn't change** — it's already a ratio of y-units to x-units, so both the numerator and denominator scale equally and cancel. The intercept scales like y.

---

## Part 7: R Code — Manual Calculation (Hotel Data)

**Dataset:** Hotel water consumption (m³) vs. occupancy (guest-nights) over n=5 weeks.

| Week | Occupancy (x) | Consumption (y) |
|------|--------------|-----------------|
| 1 | 20 | 25 |
| 2 | 50 | 35 |
| 3 | 70 | 20 |
| 4 | 100 | 30 |
| 5 | 100 | 45 |

x = occupancy (explanatory), y = consumption (response)

```r
rm(list = ls(all.names = TRUE))

# Define data
occupancy   <- c(20, 50, 70, 100, 100)
consumption <- c(25, 35, 20, 30, 45)

# Scatter plot
plot(occupancy, consumption,
     main = "Hotel: water consumption vs occupancy",
     xlab = "Occupancy (guest-nights)",
     ylab = "Water consumption (m³)",
     pch  = 16)
```

```r
# Step-by-step manual calculation
xbar <- mean(occupancy)     # 68
ybar <- mean(consumption)   # 31

sum_xx  <- sum((occupancy   - xbar)^2)                    # 4680
sum_yy  <- sum((consumption - ybar)^2)                    # 370
sum_xy  <- sum((occupancy   - xbar) * (consumption - ybar)) # 610

sx2 <- var(occupancy)       # = sum_xx / (n-1) = 1170
sy2 <- var(consumption)     # = sum_yy / (n-1) = 92.5
sxy <- cov(occupancy, consumption)  # = sum_xy / (n-1) = 152.5

# Regression coefficients
b1 <- sxy / sx2             # slope = 152.5 / 1170 ≈ 0.130
b0 <- ybar - b1 * xbar      # intercept = 31 - 0.130×68 ≈ 22.14

# Regression line: ŷ = 22.14 + 0.130 × occupancy
```

```r
# Add regression line to scatter plot
abline(a = b0, b = b1, col = "blue")

# Predict at occupancy = 75
b0 + b1 * 75   # → ≈ 31.91 m³

# Residuals
fitted_vals <- b0 + b1 * occupancy
residuals   <- consumption - fitted_vals
residuals
sum(residuals)   # → ≈ 0 (may have tiny rounding error)
```

```r
# Pearson correlation and R²
r   <- cor(occupancy, consumption)   # ≈ 0.464
r^2                                  # ≈ 0.215 → 21.5% of variance explained
```

**Results:**
- x̄ = 68, ȳ = 31
- Slope b̂₁ ≈ 0.130 → each additional guest-night adds ~0.13 m³ water consumption
- Intercept b̂₀ ≈ 22.14 → baseline consumption at zero occupancy
- Predicted at 75 guest-nights: **~31.9 m³**
- r ≈ 0.464 (moderate positive), R² ≈ 0.215

---

## Part 8: R Code — Using `lm()` (the Standard Approach)

```r
# Fit the model (formula notation: response ~ explanatory)
lm01 <- lm(consumption ~ occupancy)

# Inspect the model object
lm01            # prints intercept and slope
coef(lm01)      # named vector: (Intercept) and occupancy
summary(lm01)   # full output: coefficients, R², p-values, residuals
fitted(lm01)    # the ŷᵢ values (same as fitted_vals above)
resid(lm01)     # the residuals eᵢ
```

### Reading `summary(lm01)`:

| Output element | What it means |
|----------------|--------------|
| `Estimate` (Intercept) | b̂₀ ≈ 22.14 |
| `Estimate` (occupancy) | b̂₁ ≈ 0.130 |
| `Residual standard error` | Typical size of residuals |
| `Multiple R-squared` | R² = proportion of variance in y explained by x |
| `Adjusted R-squared` | R² adjusted for number of predictors (more relevant for multiple regression) |

```r
# Predict using the model object (preferred method)
?predict.lm
predict(lm01, newdata = data.frame(occupancy = 75))
# newdata must be a data.frame with the same column name as the predictor
```

> **Why `newdata` must be a data.frame:** `predict.lm` expects the new x values in the same format as the original data — a data.frame with the same column name used in the `lm()` formula.

---

## Part 9: `abline()` — Adding a Regression Line

```r
# Method 1: manual coefficients
abline(a = b0, b = b1, col = "blue")

# Method 2: directly from lm object
abline(lm01, col = "blue")
```

`abline(a, b)` draws the line y = a + b·x. When you pass an `lm` object directly, R extracts intercept and slope automatically.

---

## Part 10: Written Exercise Answers

### Exercise a — Guesstimate slope from scatter plot

Looking at the scatter plot: y goes from about 66 to 70 as x goes from 62 to 70 — a rise of ~4 over a run of ~8 → slope ≈ **0.5**.

### Exercise a — Calculations (father-son data)

| Quantity | Calculation | Result |
|----------|-------------|--------|
| x̄ | 800 / 12 | **66.67 in** |
| ȳ | 811 / 12 | **67.58 in** |
| Variance of x | 84.70 / 11 | **7.70 in²** |
| Covariance sxy | 40.40 / 11 | **3.67 in²** |

### Exercise b — Regression coefficients

b̂₁ = 3.67 / 7.70 = **0.477**  
b̂₀ = 67.58 − 0.477 × 66.67 = **35.78**

**Regression line:** ŷ = 35.78 + 0.477 · x

### Exercise c — First fitted value

ŷ₁ = 35.78 + 0.477 × 65 = **66.79 inches**

### Exercise d — First residual

e₁ = 68 − 66.79 = **1.21 inches**

### Exercise e — Line passes through (x̄, ȳ)

ŷ at x̄ = 35.78 + 0.477 × 66.67 = 35.78 + 31.80 = **67.58 = ȳ ✓**

### Exercise f — Interpretation

**Slope (0.477):** For every 1 extra inch of father's height, the son's predicted height is 0.477 inches taller on average. The relationship is positive but weaker than 1:1 — taller fathers have taller sons, but sons regress toward the population mean (the classic "regression to the mean" phenomenon).

**Intercept (35.78):** Predicted son's height when father's height = 0 — not meaningful in context.

### Exercise g — Units

- Intercept: **inches** (y-units)
- Slope: **inches per inch** = dimensionless

### Exercise h — Converting to cm

| Quantity | Inches | Centimetres |
|----------|--------|-------------|
| x̄ | 66.67 | **169.33 cm** |
| ȳ | 67.58 | **171.65 cm** |
| Variance of x | 7.70 in² | **49.68 cm²** |
| Covariance | 3.67 in² | **23.68 cm²** |
| Slope b̂₁ | 0.477 | **0.477** (unchanged) |
| Intercept b̂₀ | 35.78 in | **90.88 cm** |

Regression line in cm: **ŷ = 90.88 + 0.477 · x**
