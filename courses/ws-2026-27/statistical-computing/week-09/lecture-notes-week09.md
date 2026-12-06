# Statistical Computing — Week 9: Confidence Intervals

**Course:** Statistical Computing | **Lecturer:** Prof. Dr. Ulrike Grömping  
**Date:** 2026-12-03 (Week 9)  
**Exercise covered:** Exercise 09 (CLT applications, Confidence Intervals)  
**Exam relevance:** CRITICAL — prerequisite exam Dec 9, final exam Feb 3

---

## The Big Picture

This week applies the CLT to real problems and introduces **confidence intervals (CIs)** — the standard way of expressing uncertainty around a sample mean.

> **Fraud analogy:** Imagine estimating the true average order value of fraudulent transactions. You have a sample of 50 flagged orders with mean = $230, sd = $80. How confident are you that the true mean lies near $230? A CI quantifies that — giving you a range like "we're 95% sure the true mean is between $207 and $253."

---

## Part 1: Applying the CLT — Monthly Rainfall

**Setup:**  
Monthly rainfall in a region: Xi ~ ?(µ=75mm, σ²=85mm²), independent years.  
We observe the mean over n=50 years: X̄.

The distribution of X can be anything (gamma, skewed, etc.) — the shape doesn't matter for the CLT.

### CLT applied to X̄

By the Central Limit Theorem:

```
X̄ ~ N(µ, σ²/n) = N(75, 85/50) = N(75, 1.7)
```

- **Mean of X̄:** µ = 75 mm
- **Variance of X̄:** σ²/n = 85/50 = 1.7 mm²
- **SD of X̄:** √1.7 ≈ **1.304 mm**

> ⚠️ **Watch out:** σ² = 85 is the *population variance*. The variance of X̄ is σ²/n = 1.7. The SD of X̄ is √1.7, NOT √85. This is the most common mistake.

```r
# Verify in R
sigma2 <- 85
n      <- 50
var_xbar <- sigma2 / n       # 1.7
sd_xbar  <- sqrt(var_xbar)   # 1.303840
sd_xbar
```

### Part b — Standardize P(73 ≤ X̄ ≤ 77)

Standardize X̄:  `Z = (X̄ − µ) / (σ/√n) = (X̄ − 75) / √1.7`

Apply to both bounds:

```
P(73 ≤ X̄ ≤ 77) = P((73-75)/√1.7 ≤ Z ≤ (77-75)/√1.7)
                = P(-2/√1.7 ≤ Z ≤ 2/√1.7)
                = P(-k ≤ Z ≤ k)
```

where k = 2/√1.7 = 2/1.3038 ≈ **1.534**

Note that both bounds are symmetric around 75 (each ±2 from 75), so k is the same on both sides.

### Part c — Compute probability using pnorm()

```r
k <- 2 / sqrt(1.7)
k    # 1.534255

# Two equivalent ways to calculate P(-k ≤ Z ≤ k):
pnorm(k) - pnorm(-k)   # ≈ 0.875
2 * pnorm(k) - 1       # same result (uses symmetry: pnorm(-k) = 1 - pnorm(k))
```

**Result:** P(73 ≤ X̄ ≤ 77) ≈ **0.875** (87.5% chance the 50-year average is within 2mm of true mean)

### Part d — Find k such that P(-k ≤ Z ≤ k) = 0.95

We want: P(-k ≤ Z ≤ k) = 0.95

By symmetry of the standard normal, this means: P(Z ≤ k) = 0.975 (top 2.5% cut off)

```r
qnorm(0.975)   # 1.959964 ≈ 1.96
```

The critical value k = **1.96** is the number you'll see everywhere — it's the 95% z-quantile.

---

## Part 2: Confidence Intervals (Pen and Paper)

**Setup:**  
15 women in a keep-fit class. Sample measurements: n=15, x̄=129 mmHg, sx=15 mmHg.

The question: construct a **99% confidence interval** for the population mean systolic blood pressure µ.

### Part a — What is the target population?

The inference applies to: **all women who regularly participate in keep-fit classes** (at this location/age group as the sample represents).

Don't over-generalize: not "all women," not "all people."

### Part b — The CI formula

Since σ² is unknown (we only have the sample sd sx), we use the **t-distribution** (not z):

```
CI = x̄ ± t(α/2, n−1) · sx/√n
```

For a **99% CI**: α = 1 - 0.99 = 0.01, so α/2 = 0.005.

**Step 1 — Get the t critical value:**

```r
t_crit <- qt(1 - 0.01/2, df = 15 - 1)   # qt(0.995, df=14)
t_crit   # 2.976843 ≈ 2.977
```

**Step 2 — Compute the standard error:**

```
SE = sx / √n = 15 / √15 = √15 ≈ 3.873 mm
```

Note: 15/√15 = 15/√15 = √15 exactly (simplifies!). Or just compute numerically.

```r
SE <- 15 / sqrt(15)   # 3.872983
```

**Step 3 — Compute the margin of error:**

```r
margin <- t_crit * SE   # 2.977 × 3.873 ≈ 11.53
```

**Step 4 — Build the interval:**

```r
c(129 - margin, 129 + margin)   # [117.47, 140.53]
```

**Result:** 99% CI for µ ≈ **[117.5, 140.5] mmHg**

```r
# Full calculation in one block
n      <- 15
xbar   <- 129
sx     <- 15
t_crit <- qt(0.995, df = n - 1)   # 2.977
SE     <- sx / sqrt(n)             # 3.873
margin <- t_crit * SE              # 11.53
c(xbar - margin, xbar + margin)    # [117.47, 140.53]
```

### Part c — Informal interpretation

"We are 99% confident that the true mean systolic blood pressure of women who regularly participate in keep-fit classes is between approximately 117 mmHg and 141 mmHg."

### Part d — Formal (frequentist) interpretation

"If we were to repeat this study many times and construct a 99% confidence interval each time, then 99% of those intervals would contain the true population mean µ."

> **Key distinction:** The CI we computed is fixed — either it contains µ (the true mean) or it doesn't. We can't say "there is a 99% probability that µ is in this interval" because µ is a fixed (unknown) constant. The 99% refers to the **procedure**, not to this specific interval.

| Interpretation | Correct? |
|----------------|----------|
| "99% chance µ is in [117.5, 140.5]" | ❌ (µ is fixed, not random) |
| "99% of intervals from this method contain µ" | ✅ |
| "We are 99% confident µ is in [117.5, 140.5]" | ✅ (informal but acceptable) |

### Part e — Compare t-CI with z-CI

If we mistakenly used the z-distribution instead of t:

```r
z_crit <- qnorm(0.995)   # 2.575829 ≈ 2.576
t_crit <- qt(0.995, 14)  # 2.976843 ≈ 2.977
```

| | Critical value | Margin | CI width |
|--|--|--|--|
| z-based (σ known) | 2.576 | 9.98 | 19.96 |
| t-based (sx, n=14 df) | 2.977 | 11.53 | 23.06 |

The **t-CI is wider** — it accounts for extra uncertainty from estimating σ with sx in a small sample.

As n → ∞, the t-quantile → z-quantile. At n=15 (df=14), the difference is noticeable: t is ~16% larger.

> **Rule:** Always use t when σ is unknown (almost always in practice). Only use z when σ is known, which rarely happens outside textbook problems.

---

## Part 3: Confidence Intervals in R

### Part a — `confInt()` function (95% level)

```r
confInt <- function(x) {
  n      <- sum(!is.na(x))
  xbar   <- mean(x, na.rm = TRUE)
  sx     <- sd(x, na.rm = TRUE)
  t_crit <- qt(0.975, df = n - 1)
  margin <- t_crit * sx / sqrt(n)
  c(lower = xbar - margin, upper = xbar + margin)
}
```

### Part b — Extend to configurable confidence level

```r
confInt <- function(x, level = 0.95) {
  n      <- sum(!is.na(x))
  xbar   <- mean(x, na.rm = TRUE)
  sx     <- sd(x, na.rm = TRUE)
  alpha  <- 1 - level
  t_crit <- qt(1 - alpha/2, df = n - 1)
  margin <- t_crit * sx / sqrt(n)
  c(lower = xbar - margin, upper = xbar + margin)
}
```

**How the function maps to the CI formula:**

| Code | Formula role |
|------|-------------|
| `sum(!is.na(x))` | n — ignores NA values |
| `mean(x, na.rm = TRUE)` | x̄ |
| `sd(x, na.rm = TRUE)` | sx (uses n−1 denominator automatically) |
| `qt(1 - alpha/2, df = n - 1)` | t critical value for two-sided CI |
| `t_crit * sx / sqrt(n)` | margin of error |

> **Why `1 - alpha/2`?** For a 95% CI: α=0.05, α/2=0.025. We want t such that P(-t ≤ T ≤ t) = 0.95, so P(T ≤ t) = 0.975 = 1 - 0.025 = 1 - α/2.

### Part c — Apply to `airquality$Temp`

```r
data(airquality)
confInt(airquality$Temp)
# lower     upper
# 76.37...  79.40...
```

The airquality dataset has 153 observations of daily temperature (°F) in New York, May–Sep 1973.

### Part d — Compare with `t.test()`

```r
t.test(airquality$Temp)
# Output includes:
#   mean of x: 77.88235
#   95 percent confidence interval:
#    76.37143 79.39328
```

The `conf.int` from `t.test()` should match your `confInt()` exactly. If they don't, check whether you're handling NAs consistently.

> **Shortcut in practice:** `t.test(x)$conf.int` gives you the interval as a vector. But understanding how to build it from scratch is what the exam tests.

---

## Part 4: Key Formulas — Exam Cheatsheet

### CLT for X̄

```
X̄ ~ N(µ, σ²/n)        [approximately, for large n]

Z = (X̄ − µ) / (σ/√n)  [standard normal]
```

### Confidence interval (σ unknown — use t)

```
CI = x̄ ± t(α/2, n−1) · sx/√n

where:
  α     = 1 − confidence level
  α/2   = half-tail probability
  n−1   = degrees of freedom
  sx    = sample standard deviation
  sx/√n = standard error of x̄
```

### R commands

| Task | R command |
|------|-----------|
| t critical value | `qt(1 - alpha/2, df = n - 1)` |
| z critical value | `qnorm(1 - alpha/2)` |
| CI from first principles | `xbar ± qt(0.975, n-1) * sx / sqrt(n)` |
| Standard t-test + CI | `t.test(x)` |
| Standard error of x̄ | `sd(x) / sqrt(n)` |

---

## Part 5: Common Mistakes to Avoid

| Mistake | Correct version |
|---------|----------------|
| Using σ²/n as the SD of X̄ | SD(X̄) = √(σ²/n) |
| Using z instead of t for small n with unknown σ | Use `qt(...)` not `qnorm(...)` |
| Saying "95% probability µ is in the interval" | "95% of such intervals contain µ" |
| Forgetting to handle NA in confInt() | Use `na.rm = TRUE` and `sum(!is.na(x))` |
| Using n instead of n−1 degrees of freedom | df = n−1 always for one-sample t |

---

## Part 6: Building Intuition

**What does confidence level mean?**

Imagine you repeat the blood pressure study 100 times, each time with 15 different women. Each time you get a different x̄ and sx, so each time you get a different interval. Approximately 99 of those 100 intervals will contain the true µ. One will miss.

The interval you compute from *your one sample* is just one of those 100. You don't know if it's one of the lucky 99 or the unlucky 1.

**Wider CI = more confident (but less precise):**

| Level | t_crit (df=14) | Margin | Interval width |
|-------|----------------|--------|----------------|
| 90% | qt(0.95, 14) = 1.761 | 6.82 | 13.63 |
| 95% | qt(0.975, 14) = 2.145 | 8.31 | 16.63 |
| 99% | qt(0.995, 14) = 2.977 | 11.53 | 23.06 |

More confidence requires a wider net.

---

## Key Concepts Summary

| Concept | What to remember |
|---------|-----------------|
| CLT variance | Var(X̄) = σ²/n (NOT σ/√n — that's the SD) |
| Standardize X̄ | Z = (X̄ − µ) / (σ/√n) |
| P(-k ≤ Z ≤ k) in R | `2 * pnorm(k) - 1` or `pnorm(k) - pnorm(-k)` |
| Find k for 95% coverage | `qnorm(0.975)` = 1.96 |
| CI formula | x̄ ± t(α/2, n−1) · sx/√n |
| Formal CI interpretation | 99% of *all such intervals* (from repeated experiments) contain µ |
| t vs z | Always use t (σ unknown); t → z as n → ∞ |
| confInt() | Needs: n, x̄, sx, t_crit, margin |
| NA handling | `sum(!is.na(x))` for n, `na.rm = TRUE` in mean/sd |
| Check result | Compare confInt() with `t.test(x)$conf.int` |
