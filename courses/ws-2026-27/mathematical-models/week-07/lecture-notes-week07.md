# Mathematical Models — Week 7 Lecture Notes
**Course:** Mathematical Models  
**Instructor:** Prof. Dr. Marlene Müller  
**Date:** Tuesday, November 17, 2026  
**Topics:** Variance · Sum of Independent RVs · Bernoulli & Binomial Distributions · R Distribution Functions

---

## Part 1: Variance and Standard Deviation

### Definitions

**E(X) = Σₓ x · f(x)** — expected value (probability-weighted average)

**Var(X) = E[(X − E(X))²] = Σₓ (x − E(X))² · f(x)**

Equivalent shortcut formula (almost always easier to compute):

**Var(X) = E(X²) − [E(X)]²**

where **E(X²) = Σₓ x² · f(x)**

**SD(X) = σ = √Var(X)** — standard deviation (same units as X)

### Why variance matters
- E(X) tells you the center
- Var(X) tells you the spread — how much results vary around the center
- SD is preferred over Var for interpretation because it's in the same units as X

### Worked Example — Exercise 1

X ∈ {-1, 0, 1}, E(X)=0, Var(X)=0.4. Find the pdf.

**Step 1 — Set up equations:**  
Let p = f(-1), q = f(0), r = f(1)

(1) p + q + r = 1  
(2) E(X) = -1·p + 0·q + 1·r = r - p = 0  → p = r  
(3) Var(X) = E(X²) - 0 = E(X²) = (-1)²p + 0²q + 1²r = p + r = 2p = 0.4  → p = 0.2

**Step 2 — Solve:**  
p = r = 0.2, q = 1 - 0.2 - 0.2 = **0.6**

| x    | -1  | 0   | 1   |
|------|-----|-----|-----|
| f(x) | 0.2 | 0.6 | 0.2 |

**CDF:**
- F(x) = 0 for x < -1
- F(x) = 0.2 for -1 ≤ x < 0
- F(x) = 0.8 for 0 ≤ x < 1
- F(x) = 1 for x ≥ 1

---

## Part 2: Sum of Independent Random Variables

### Setting

If X₁ and X₂ are **independent** RVs (knowing X₁ tells you nothing about X₂), and Y = X₁ + X₂:

**E(Y) = E(X₁) + E(X₂)**  
**Var(Y) = Var(X₁) + Var(X₂)** ← only valid when independent!

### Computing pdf of Y (convolution)

For each value y, sum over all ways to split y = x₁ + x₂:

**P(Y = y) = Σ_{x} P(X₁ = x) · P(X₂ = y-x)**

This is called a **convolution** — multiplying all probability pairs that add up to y.

### Worked Example — Car Salesman (Exercise 2)

X = cars sold per day: f(0)=0.6, f(1)=0.3, f(2)=0.1  
Y = X₁ + X₂ = cars sold in 2 days (X₁, X₂ independent)

**E(X) = 0·0.6 + 1·0.3 + 2·0.1 = 0.5**

**E(X²) = 0²·0.6 + 1²·0.3 + 2²·0.1 = 0 + 0.3 + 0.4 = 0.7**

**Var(X) = 0.7 - 0.25 = 0.45**, SD(X) = √0.45 ≈ 0.671

**(a) pdf of Y — convolution table:**

| Y=y | Combinations (x₁+x₂=y) | P(Y=y) |
|-----|--------------------------|--------|
| 0   | 0+0 | 0.6×0.6 = **0.36** |
| 1   | 0+1, 1+0 | 0.6×0.3 + 0.3×0.6 = **0.36** |
| 2   | 0+2, 1+1, 2+0 | 0.6×0.1 + 0.3×0.3 + 0.1×0.6 = 0.06+0.09+0.06 = **0.21** |
| 3   | 1+2, 2+1 | 0.3×0.1 + 0.1×0.3 = **0.06** |
| 4   | 2+2 | 0.1×0.1 = **0.01** |

Sum: 0.36+0.36+0.21+0.06+0.01 = **1.00** ✓

**(b) E(Y) and Var(Y):**

E(Y) = E(X₁)+E(X₂) = 0.5+0.5 = **1.0**  
Var(Y) = Var(X₁)+Var(X₂) = 0.45+0.45 = **0.90**  
SD(Y) = √0.90 ≈ **0.949**

*Verify directly:* E(Y) = 0·0.36+1·0.36+2·0.21+3·0.06+4·0.01 = 0+0.36+0.42+0.18+0.04 = 1.0 ✓

---

## Part 3: Linear Transformations of RVs

If W = a + b·X (a and b are constants):

**E(W) = a + b·E(X)**  
**Var(W) = b²·Var(X)**  
**SD(W) = |b|·SD(X)**

The variance formula squares b — adding a constant shifts the distribution but doesn't change spread; multiplying by b scales the spread.

### Worked Example — Earnings (Exercise 2c)

Daily earnings W = 80 + 150·X

E(W) = 80 + 150·E(X) = 80 + 150·0.5 = 80 + 75 = **€155 per day**

For 2 days (W₁ + W₂ = 160 + 150·Y):  
E(W₁+W₂) = 160 + 150·E(Y) = 160 + 150·1.0 = **€310 for 2 days**

---

## Part 4: Bernoulli Distribution

**X ~ B(1, p)** — the simplest possible RV: exactly two outcomes (success/failure)

| x    | 0   | 1 |
|------|-----|---|
| f(x) | 1-p | p |

**E(X) = p**  
**Var(X) = p(1−p)**

This is a special case of the Binomial with n=1 (one trial).

**Example:** Spam email with 60% chance → X~B(1, 0.6)  
f(0) = 0.4 (not spam), f(1) = 0.6 (spam), E(X) = 0.6

In R: `dbinom(0:1, size=1, prob=0.6)` → c(0.4, 0.6)

---

## Part 5: Binomial Distribution (New Major Topic)

### Setup

Repeat a Bernoulli trial n times independently. Count successes. X = "number of successes in n independent trials."

**X ~ B(n, p)** where:
- n = number of trials
- p = probability of success on each trial
- k = 0, 1, 2, ..., n (possible values)

### pdf Formula

**f(k) = P(X = k) = C(n,k) · p^k · (1−p)^(n−k)**

**Why:** C(n,k) ways to pick which k trials succeed × p^k probability those k succeed × (1-p)^(n-k) probability the other n-k fail.

### Key formulas

**E(X) = n · p**  
**Var(X) = n · p · (1−p)**  
**SD(X) = √(n · p · (1−p))**

### Worked Example — Rainy Days (Exercise 3)

P(rain) = 1/6, n=10 days (independent). P(at least 1 rainy day)?

X ~ B(10, 1/6) = "number of rainy days in 10 days"

P(X ≥ 1) = 1 − P(X = 0) = 1 − C(10,0) · (1/6)^0 · (5/6)^10  
= 1 − (5/6)^10 = 1 − 0.1615 ≈ **0.8385**

About an 84% chance of at least one rainy day in 10 days.

In R: `1 - dbinom(0, size=10, prob=1/6)` → 0.8385

**"At least 1" trick:** Always use complement: P(X≥1) = 1 - P(X=0)

### Worked Example — B(4, 0.2) vs B(4, 0.8) (Exercise 4)

**(a) pdf values:**

| k | C(4,k) | X₁~B(4,0.2) | X₂~B(4,0.8) |
|---|--------|-------------|-------------|
| 0 | 1 | 1·1·0.8⁴ = **0.4096** | 1·1·0.2⁴ = **0.0016** |
| 1 | 4 | 4·0.2·0.8³ = **0.4096** | 4·0.8·0.2³ = **0.0256** |
| 2 | 6 | 6·0.04·0.64 = **0.1536** | 6·0.64·0.04 = **0.1536** |
| 3 | 4 | 4·0.008·0.8 = **0.0256** | 4·0.512·0.2 = **0.4096** |
| 4 | 1 | 1·0.0016·1 = **0.0016** | 1·0.4096·1 = **0.4096** |

Notice: X₂~B(4,0.8) is the **mirror image** of X₁~B(4,0.2). This follows from the symmetry C(n,k) = C(n,n-k) and swapping p and 1-p.

**(b) P(X > 3):**  
P(X₁ > 3) = P(X₁ = 4) = **0.0016**  
P(X₂ > 3) = P(X₂ = 4) = **0.4096**

**(c) E, Var, SD:**

| | X₁~B(4,0.2) | X₂~B(4,0.8) |
|--|-------------|-------------|
| E(X) = n·p | 4·0.2 = **0.8** | 4·0.8 = **3.2** |
| Var(X) = n·p·(1-p) | 4·0.2·0.8 = **0.64** | 4·0.8·0.2 = **0.64** |
| SD(X) = √Var | √0.64 = **0.8** | √0.64 = **0.8** |

Same variance! Because p(1-p) is symmetric around p=0.5.

---

## Part 6: R Distribution Functions

### The 4-Prefix System

Every distribution in R has 4 functions built from the same prefix:

| Prefix | Function | What it gives |
|--------|----------|---------------|
| **d** | `dbinom` | **pdf**: P(X = x) |
| **p** | `pbinom` | **CDF**: P(X ≤ x) |
| **q** | `qbinom` | **Quantile**: smallest x such that P(X≤x) ≥ p (inverse CDF) |
| **r** | `rbinom` | **Random numbers**: generate n samples from the distribution |

Same pattern for all distributions: `dnorm`, `pnorm`, `qnorm`, `rnorm` (normal); `dpois`, `ppois`, `qpois`, `rpois` (Poisson), etc.

### Binomial examples in R

```r
# B(3, 0.5) — pdf and CDF
pdf <- dbinom(0:3, size=3, prob=0.5)   # → 0.125 0.375 0.375 0.125
cdf <- pbinom(0:3, size=3, prob=0.5)   # → 0.125 0.500 0.875 1.000
rbind(0:3, pdf, cdf)

# B(4, 0.2) — full pdf
dbinom(0:4, size=4, prob=0.2)   # → 0.4096 0.4096 0.1536 0.0256 0.0016

# P(X≥1) for rainy days
1 - dbinom(0, size=10, prob=1/6)   # → 0.8385

# P(X>3) = P(X=4)
dbinom(4, size=4, prob=0.2)        # → 0.0016
1 - pbinom(3, size=4, prob=0.2)    # → same
```

### Discrete Uniform / Sampling in R

```r
# Simulate rolling a fair die 10000 times
n <- 10000
x <- sample(1:6, n, replace=TRUE)   # sample(values, n, replace=TRUE)
table(x)                             # count each outcome
barplot(table(x))                    # visualize (use barplot, not pie!)

# Simulate fair coin (0 and 1)
x <- sample(0:1, 100, replace=TRUE)

# Coin with H and T labels
x <- sample(c("H", "T"), 100, replace=TRUE)
```

**Key point:** `replace=TRUE` = sampling with replacement = each draw independent

---

## Summary Table — Key Formulas

| | Formula |
|--|---------|
| E(X) | Σₓ x·f(x) |
| E(X²) | Σₓ x²·f(x) |
| Var(X) | E(X²) − [E(X)]² |
| SD(X) | √Var(X) |
| E(a + bX) | a + b·E(X) |
| Var(a + bX) | b²·Var(X) |
| E(X₁+X₂) | E(X₁) + E(X₂) |
| Var(X₁+X₂) | Var(X₁)+Var(X₂) if independent |
| Bernoulli B(1,p): E | p |
| Bernoulli B(1,p): Var | p(1−p) |
| Binomial B(n,p): f(k) | C(n,k)·p^k·(1-p)^(n-k) |
| Binomial B(n,p): E | n·p |
| Binomial B(n,p): Var | n·p·(1−p) |

---

## Key Connections to Fraud/Risk

**Binomial → fraud detection threshold:**  
If p = 0.01 (1% fraud rate) and you review n=100 transactions, X~B(100,0.01).  
E(X) = 1 fraud expected. P(X=0) = 0.99^100 ≈ 0.366 — 37% chance you review 100 clean ones.

**Variance → fraud rate volatility:**  
Var(X) = n·p·(1-p). At p=0.5 variance is highest; at p→0 or p→1 variance is lowest.  
A fraud team wants low variance (predictable volume) → concentrate on extreme-p segments.

**Convolution → multi-channel fraud:**  
Daily fraud count = channel_A + channel_B + channel_C. If independent, E = sum of channel means, Var = sum of channel variances. This justifies adding fraud rates across segments.

**Linear transformation → monetized loss:**  
If X = fraud count, loss per fraud = $500, E(loss) = 500·E(X). Same formula as the car salesman earnings.
