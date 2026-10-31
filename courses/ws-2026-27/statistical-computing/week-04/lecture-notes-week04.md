# Statistical Computing — Week 4: Jointly Summarising Two Variables

**Course:** Statistical Computing | **Lecturer:** Prof. Dr. Ulrike Grömping  
**Date:** 2026-10-28 (Week 4 — exercise session 3)  
**Exercise covered:** Exercise 05 (Jointly summarising two variables)

---

## Setup

```r
rm(list = ls(all.names = TRUE))
library(carData)
data(TitanicSurvival)
```

`rm(list = ls(all.names = TRUE))` — clears **all** objects from the global environment (including hidden `.` objects). Essential at the start of each script so you're never accidentally using a variable from a previous session.

---

## Part 1: Contingency Tables (Two Categorical Variables)

### The TitanicSurvival Dataset

```r
?TitanicSurvival     # read documentation
summary(TitanicSurvival)
```

Variables: `survived` (yes/no), `sex` (female/male), `passengerClass` (1st/2nd/3rd), `age` (continuous, has NAs).

**Plausibility check via `summary()`:** does the class distribution look reasonable? Are the proportions consistent with historical records? (~32% survived, 1st class ~25% of passengers, etc.)

### Building Contingency Tables

```r
# One-way: how many survived vs died?
tab_surv <- table(TitanicSurvival$survived)
prop.table(tab_surv)   # relative frequencies

# Two-way contingency table
# dnn = "dimension names" labels the rows and columns
tab <- table(TitanicSurvival$survived,
             TitanicSurvival$passengerClass,
             dnn = c("Survived", "Class"))
tab
```

### Three Types of Relative Frequency

```r
# Overall: what proportion of ALL passengers are in each cell?
round(prop.table(tab), 3)

# Row %: conditioned on survival (rows sum to 1)
round(prop.table(tab, margin = 1), 3)

# Column %: conditioned on class (columns sum to 1)
round(prop.table(tab, margin = 2), 3)
```

**Which margin to use?**

Depends on which variable is the "cause" (explanatory) and which is the "effect" (response):

- **"Did passenger class affect survival chances?"** → Condition on class → `margin=2` (column %)
- **"Of survivors, where did they come from?"** → Condition on survival → `margin=1` (row %)

### Reading the Four Key Questions

Using column percentages (class → survival direction):

| Question | Where to look | Answer |
|----------|--------------|--------|
| i) Proportion who were 1st class AND survived | Overall table (no margin) | Cell [yes, 1st] / total |
| ii) Of 1st class, proportion survived | Column % for 1st class | `prop.table(tab, 2)[yes, 1st]` |
| iii) Of 3rd class, proportion survived | Column % for 3rd class | `prop.table(tab, 2)[yes, 3rd]` |
| iv) Of survivors, proportion were 3rd class | Row % for "yes" row | `prop.table(tab, 1)[yes, 3rd]` |

> **Key concept:** iii) and iv) are different questions answered by different margins. "What fraction of 3rd class survived?" ≠ "What fraction of survivors were 3rd class?" — this is conditional probability in action.

Typical results (approximately):
- 1st class survival rate: ~62% survived
- 3rd class survival rate: ~25% survived
- Of those who survived: ~32% were 3rd class

---

## Part 2: Bar Charts for Two Categorical Variables

```r
# Single variable
barplot(table(TitanicSurvival$survived),
        main = "Titanic survival",
        ylab = "Frequency")

# Two variables — stacked (default)
barplot(table(TitanicSurvival$survived, TitanicSurvival$passengerClass),
        main  = "Titanic: survival by class",
        xlab  = "Passenger class",
        ylab  = "Frequency",
        legend = TRUE)

# beside=TRUE → grouped (side by side)
barplot(table(TitanicSurvival$survived, TitanicSurvival$passengerClass),
        beside = TRUE,
        legend = TRUE,
        main   = "Titanic: survival by class",
        xlab   = "Passenger class",
        ylab   = "Frequency")
```

### Effect of Variable Order in `table()`

```r
# survived first → bars represent classes, split by survival
table(TitanicSurvival$survived, TitanicSurvival$passengerClass)
# → 3 groups (1st/2nd/3rd), each bar split survived/not

# passengerClass first → bars represent survived/not, split by class
table(TitanicSurvival$passengerClass, TitanicSurvival$survived)
# → 2 groups (no/yes), each bar split by class
```

The first variable in `table()` becomes the **rows**, which are the **bar segments**. The second becomes the **columns**, which become the **bar groups** on the x-axis.

### Relative Frequency Bar Charts (Two Key Variants)

**Variant 1: Relative survival within each class** (column %, class on x-axis)

Answers: "Within each class, what fraction survived vs died?"

```r
# Use column proportions: prop.table(tab, margin=2)
tab2 <- table(TitanicSurvival$survived, TitanicSurvival$passengerClass)
col_props <- prop.table(tab2, margin = 2)

barplot(col_props,
        beside = TRUE,
        legend = TRUE,
        main   = "titanic data: passenger survival",
        xlab   = "passenger class",
        ylab   = "relative frequencies",
        args.legend = list(title = "Survival"))
```

**Variant 2: Class composition within survival groups** (row %, survival on x-axis)

Answers: "Of those who survived/died, what class distribution did they have?"

```r
# Use row proportions: prop.table(tab, margin=1)
tab3 <- table(TitanicSurvival$passengerClass, TitanicSurvival$survived)
row_props <- prop.table(tab3, margin = 2)

barplot(row_props,
        beside = TRUE,
        legend = TRUE,
        main   = "titanic data: passenger survival",
        xlab   = "passenger class",
        ylab   = "relative frequencies",
        args.legend = list(title = "Survival"))
```

---

## Part 3: Qualitative + Quantitative — `tapply()`

The tool for computing a statistic on a quantitative variable **split by** a categorical variable.

```r
library(carData)
data(Prestige)

# Read as: "apply median() to income, split by type"
tapply(Prestige$income, INDEX = Prestige$type, FUN = median)

# Other summary functions work the same way
tapply(Prestige$income, INDEX = Prestige$type, FUN = mean)
tapply(Prestige$income, INDEX = Prestige$type, FUN = sd)

# Pass extra arguments to the function (after FUN=)
tapply(Prestige$income, INDEX = Prestige$type, FUN = mean, trim = 0.1)

# Q1 and Q3 per group (quantile returns 2 values → list output)
tapply(Prestige$income, INDEX = Prestige$type,
       FUN = quantile, probs = c(0.25, 0.75))
```

### Trimmed Mean

`mean(x, trim = 0.1)` — removes the lowest 10% and highest 10% of values before computing the mean. Robust to extreme outliers. Useful when a few very high incomes (e.g. top executives) would pull the regular mean upward.

**When trimmed mean ≪ regular mean:** indicates outliers or right-skew pulling the mean up.

```r
# Box plot: visual complement to tapply()
boxplot(income ~ type, data = Prestige,
        main = "Income by occupation type",
        xlab = "Type", ylab = "Income ($)",
        col  = "lightblue")
# Check: tapply medians should match the lines in each box
```

---

## Part 4: Two Quantitative Variables — Scatter Plot, Covariance, Correlation

### Scatter Plots

```r
# education (explanatory) on x, prestige (response) on y
plot(Prestige$education, Prestige$prestige,
     main = "Prestige vs Education",
     xlab = "Average years of education",
     ylab = "Prestige score",
     pch  = 16,      # filled circles
     col  = "steelblue")
```

**Which variable goes on which axis?**
- **x-axis:** explanatory (cause) — what you control or hypothesize drives the outcome
- **y-axis:** response (effect) — what you're trying to predict/explain
- Here: more education → higher prestige, so education = x.

### Covariance and Pearson Correlation

```r
cov(Prestige$education, Prestige$prestige)   # covariance (units: years × prestige points)
cor(Prestige$education, Prestige$prestige)   # Pearson r (dimensionless, −1 to +1)

# Verify: r = cov(x,y) / (sd(x) × sd(y))
cov(Prestige$education, Prestige$prestige) /
  (sd(Prestige$education) * sd(Prestige$prestige))
```

### Interpreting Pearson's r

| r value | Interpretation |
|---------|---------------|
| +0.9 to +1.0 | Very strong positive |
| +0.7 to +0.9 | Strong positive |
| +0.4 to +0.7 | Moderate positive |
| +0.2 to +0.4 | Weak positive |
| ~0 | No linear relationship |
| Negative values | Same but inverse direction |

**Education–Prestige:** r ≈ 0.85 → strong positive linear relationship. More education strongly predicts higher prestige.

**Education–Income:** r ≈ 0.58 → moderate positive. Income has more spread (outliers like doctors, lawyers) that weaken the linear relationship.

### Spearman's Rank Correlation

```r
cor(Prestige$education, Prestige$income, method = "spearman")
```

Spearman's ρ (rho) correlates the **ranks** of the values rather than the values themselves. More robust to:
- Outliers (extreme incomes don't distort it as much)
- Non-linear (but monotone) relationships

**When Spearman ρ >> Pearson r:** the relationship exists but is non-linear (e.g. exponential). The outliers in income inflate the perceived non-linearity for Pearson.

---

## Part 5: Missing Values in Context

The `age` variable in TitanicSurvival has NAs — but the pattern of missingness matters.

```r
mean(TitanicSurvival$age)             # → NA (contains NAs)
mean(TitanicSurvival$age, na.rm=TRUE) # → mean of known ages only

# Mean age by survival status
tapply(TitanicSurvival$age, INDEX = TitanicSurvival$survived,
       FUN = mean, na.rm = TRUE)

# Mean age by class AND survival (two-way tapply using a list index)
tapply(TitanicSurvival$age,
       INDEX = list(TitanicSurvival$survived, TitanicSurvival$passengerClass),
       FUN = mean, na.rm = TRUE)
```

### Investigating Missingness — Is It Random?

```r
# Create a logical variable: is age missing?
TitanicSurvival$ageMissing <- is.na(TitanicSurvival$age)

# Contingency table: missingness vs class
tab_miss <- table(TitanicSurvival$ageMissing,
                  TitanicSurvival$passengerClass)
tab_miss

# Proportion missing within each class
round(prop.table(tab_miss, margin = 2), 3)
```

**Why this matters:** If 3rd class passengers are much more likely to have missing ages, then `na.rm=TRUE` analyses of age are biased — the "mean age" you compute is the mean age of passengers *whose age was recorded*, not of all passengers. For 3rd class, many ages may be missing, so the computed 3rd class mean age may be unrepresentative.

> **Key principle (Missing Data):** Missing Not At Random (MNAR) — when missingness correlates with other variables — introduces bias. Simply dropping NAs is only safe when missingness is completely random.

---

## Part 6: Written Exercise — Correlation Coefficient by Hand

Data (n=5):

| x | y |
|---|---|
| 1 | 2 |
| 6 | 14 |
| 7 | 13 |
| 2 | 5 |
| 4 | 6 |

**Step 1 — Means:**  
x̄ = (1+6+7+2+4)/5 = 20/5 = **4**  
ȳ = (2+14+13+5+6)/5 = 40/5 = **8**

**Step 2 — Deviations table:**

| xᵢ | yᵢ | xᵢ−x̄ | (xᵢ−x̄)² | yᵢ−ȳ | (yᵢ−ȳ)² | (xᵢ−x̄)(yᵢ−ȳ) |
|----|-----|--------|----------|------|---------|--------------|
| 1 | 2 | −3 | 9 | −6 | 36 | 18 |
| 6 | 14 | 2 | 4 | 6 | 36 | 12 |
| 7 | 13 | 3 | 9 | 5 | 25 | 15 |
| 2 | 5 | −2 | 4 | −3 | 9 | 6 |
| 4 | 6 | 0 | 0 | −2 | 4 | 0 |
| **Sum** | | 0 | **26** | 0 | **110** | **51** |

**Step 3 — Variance and SD:**  
sₓ² = 26/(5−1) = 6.5 → sₓ = √6.5 ≈ **2.550**  
sᵧ² = 110/(5−1) = 27.5 → sᵧ = √27.5 ≈ **5.244**

**Step 4 — Covariance:**  
cov(X,Y) = 51/(5−1) = 51/4 = **12.75**

**Step 5 — Pearson's r:**  
r = cov(X,Y) / (sₓ · sᵧ) = 12.75 / (2.550 × 5.244) = 12.75 / 13.373 ≈ **0.953**

**Interpretation:** Very strong positive linear relationship. As x increases, y increases nearly proportionally.

### Regression Line (least-squares)

**Slope:** b₁ = cov(X,Y) / sₓ² = 12.75 / 6.5 ≈ **1.962**

**Intercept:** b₀ = ȳ − b₁·x̄ = 8 − 1.962×4 = 8 − 7.846 ≈ **0.154**

**Regression line: ŷ = 0.154 + 1.962·x**

**Interpretation of slope:** For each additional unit of x, y increases by approximately **1.96 units** on average.

**Coefficient of determination:** R² = r² = 0.953² ≈ **0.908**

**Interpretation:** The linear model explains approximately **91% of the variance** in y. Very good fit.

**Verify in R:**
```r
x <- c(1, 6, 7, 2, 4)
y <- c(2, 14, 13, 5, 6)
cor(x, y)
cov(x, y)
cov(x, y) / (sd(x) * sd(y))     # same as cor()
lm(y ~ x)                         # regression line coefficients
```
