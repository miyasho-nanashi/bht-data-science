# Mathematical Models — Week 8 Lecture Notes
**Course:** Mathematical Models  
**Instructor:** Prof. Dr. Marlene Müller  
**Date:** Tuesday, November 24, 2026  
**Topics:** Geometric Distribution · Poisson Distribution · Hypergeometric Distribution · Calculus Refresher (Linear, Exponential, Logarithmic Functions)

---

## Part 1: Geometric Distribution

### What it models

**"How many trials until the first success?"**  
Repeat independent Bernoulli trials (each with success probability p) until the first success. X = total number of trials.

### Course definition (Geo1) — X starts at 1

X ∈ {1, 2, 3, ...}

**f(k) = P(X = k) = p · (1−p)^(k−1)**

"Fail (k-1) times, then succeed once."

**E(X) = 1/p** — on average, need 1/p trials  
**Var(X) = (1−p) / p²**  
**SD(X) = √(1−p) / p**

### Key shortcut formulas

**P(X ≤ k) = 1 − (1−p)^k** — probability of succeeding within k trials  
**P(X > k) = (1−p)^k** — probability of needing more than k trials  
→ This equals "all k trials fail" = (1-p)^k

### Memoryless property

P(X > a + b | X > a) = P(X > b)

Past failures tell you nothing about the future. If you've already failed 10 times, your next trial still has probability p of success. The die/coin has no memory.

### Worked Example — Exercise 1

**(i) Coin: p = 0.5 (success = "tail")**

(a) P(need < 3 trials) = P(X < 3) = P(X ≤ 2) = 1 − (0.5)^2 = 1 − 0.25 = **0.75**

(b) P(need > 5 trials) = P(X > 5) = (0.5)^5 = **0.03125**

(c) E(X) = 1/0.5 = **2 trials**

---

**(ii) Die: p = 2/6 = 1/3 (success = "roll 4 or 5")**

(a) P(X < 3) = 1 − (2/3)^2 = 1 − 4/9 = 5/9 ≈ **0.5556**

(b) P(X > 5) = (2/3)^5 = 32/243 ≈ **0.1317**

(c) E(X) = 1/(1/3) = **3 trials**

---

### R — Geo0 vs Geo1 (important difference!)

R's `dgeom`/`pgeom` use **Geo0** = number of FAILURES before first success.  
If Geo1 says "need k trials", Geo0 says "had k-1 failures".

| Course (Geo1) | R (Geo0) |
|---------------|----------|
| P(X = k) | `dgeom(k-1, prob)` |
| P(X ≤ k) | `pgeom(k-1, prob)` |
| P(X > k) | `1 - pgeom(k-1, prob)` |
| P(X < k) = P(X ≤ k-1) | `pgeom(k-2, prob)` |

```r
# Coin (p=0.5): P(X < 3) = P(X ≤ 2) → R: pgeom(1, 0.5)
pgeom(1, prob=0.5)        # → 0.75 ✓

# Coin (p=0.5): P(X > 5) → R: 1-pgeom(4, 0.5)
1 - pgeom(4, prob=0.5)   # → 0.03125 ✓

# Die (p=1/3): P(X < 3) → R: pgeom(1, 1/3)
pgeom(1, prob=1/3)       # → 0.5556 ✓

# Die (p=1/3): P(X > 5) → R: 1-pgeom(4, 1/3)
1 - pgeom(4, prob=1/3)  # → 0.1317 ✓
```

---

## Part 2: Poisson Distribution

### What it models

**"Number of rare events in a fixed time (or space) interval."**

Assumptions:
- Events happen at a constant average rate λ (lambda) per unit time
- Events are independent of each other
- Two events can't happen at the exact same instant

**X ~ Poi(λ)**, X ∈ {0, 1, 2, ...}

### pdf Formula

**f(k) = P(X = k) = e^(−λ) · λ^k / k!**

where e = 2.71828... (Euler's number)

**E(X) = λ**  
**Var(X) = λ**  
*(mean and variance are both equal to λ — unique feature of Poisson)*

### Scaling property (slide 69)

If X₁ ~ Poi(λ₁) and X₂ ~ Poi(λ₂) and they are **independent**:

**X₁ + X₂ ~ Poi(λ₁ + λ₂)**

→ For 10 minutes with λ=3/min: Y = X₁+...+X₁₀ ~ Poi(30)

### Worked Example — Exercise 2 (Call center, λ = 3/min)

**(a) P(X = 0) — no calls in 1 minute:**  
P(X=0) = e^(-3) · 3^0 / 0! = e^(-3) ≈ **0.0498**

**(b) P(X = 3) — exactly 3 calls:**  
P(X=3) = e^(-3) · 27 / 6 = e^(-3) · 4.5 ≈ **0.2240**

**(c) P(X > 2) — more than 2 calls in 1 minute:**  
P(X>2) = 1 − P(X=0) − P(X=1) − P(X=2)

| k | f(k) |
|---|------|
| 0 | e^(-3) ≈ 0.0498 |
| 1 | 3·e^(-3) ≈ 0.1494 |
| 2 | 4.5·e^(-3) ≈ 0.2240 |
| ≤2 total | ≈ **0.4232** |

P(X > 2) = 1 − 0.4232 ≈ **0.5768**

**(d) P(Y > 2) — more than 2 calls in 10 minutes:**  
Y ~ Poi(30). P(Y=0), P(Y=1), P(Y=2) are all astronomically small (e^(-30) ≈ 9.4×10^(-14)).  
P(Y > 2) ≈ **1.0000** (essentially certain)

```r
# P(X=0), P(X=3) for Poi(3)
dpois(0, lambda=3)   # → 0.04979
dpois(3, lambda=3)   # → 0.2240

# P(X>2) for Poi(3)
1 - ppois(2, lambda=3)   # → 0.5768

# P(Y>2) for Poi(30) — 10 minutes
1 - ppois(2, lambda=30)  # → 1.000000 (practically 1)
```

---

## Part 3: Hypergeometric Distribution

### What it models

**"Number of successes when sampling WITHOUT replacement."**

Compare to Binomial: Binomial assumes each trial independent (sampling WITH replacement). Hypergeometric: once you pick an item, it's gone.

Setup:
- Total population: **N** items
- Of which **M** are "successes" (special items)
- Draw **n** items without replacement
- X = number of successes in the sample

**X ~ H(N, M, n)**

### pdf Formula

**f(k) = C(M, k) · C(N−M, n−k) / C(N, n)**

"Choose k successes from the M special items × choose n-k failures from the N-M ordinary items, over all ways to choose n from N."

**E(X) = n · M/N** ← makes intuitive sense: fraction M/N of population is special  
**Var(X) = n · (M/N) · (1 − M/N) · (N−n)/(N−1)**

### R — dhyper parameters

`dhyper(x, m, n, k)` where:
- `m` = number of successes in population (M)
- `n` = number of failures in population (N−M)
- `k` = sample size (n in our notation above)

### Worked Example — German Lotto 6/49 (Exercise 3)

Setup: N=49, M=6 (player's numbers = "successes"), n=6 (drawn numbers)

**C(49, 6) = 13,983,816** total possible outcomes

**(a) P(exactly 3 matches):**  
f(3) = C(6,3) · C(43,3) / C(49,6)  
= 20 · 12341 / 13,983,816  
= 246,820 / 13,983,816 ≈ **0.01765** (≈ 1 in 57)

**(b) P(at least 3 matches):**

| Matches | Numerator | Probability |
|---------|-----------|-------------|
| 3 | C(6,3)·C(43,3) = 20·12341 = 246,820 | 0.017650 |
| 4 | C(6,4)·C(43,2) = 15·903 = 13,545 | 0.000969 |
| 5 | C(6,5)·C(43,1) = 6·43 = 258 | 0.0000185 |
| 6 | C(6,6)·C(43,0) = 1·1 = 1 | 7.15×10^(-8) |

P(X ≥ 3) ≈ **0.01864** (≈ 1 in 54)

**(c) P(all 6 match — jackpot):**  
f(6) = 1 / C(49,6) = 1 / 13,983,816 ≈ **7.15 × 10^(-8)**  
(≈ 1 in 14 million)

```r
# H(N=49, M=6, n=6)
# In R: dhyper(x, m=6, n=43, k=6)

dhyper(3, m=6, n=43, k=6)  # → 0.01765 (exactly 3)
dhyper(6, m=6, n=43, k=6)  # → 7.15e-8 (jackpot)

# P(X >= 3)
sum(dhyper(3:6, m=6, n=43, k=6))  # → 0.01864

# or using CDF:
1 - phyper(2, m=6, n=43, k=6)     # → 0.01864
```

---

## Part 4: Calculus Refresher — Linear & Exponential Functions

### Linear Functions: f(x) = mx + b

| Parameter | Meaning |
|-----------|---------|
| m = slope | change in y per unit x; m>0 → goes up; m<0 → goes down; m=0 → horizontal |
| b = y-intercept | value of f(0) = where line crosses y-axis |
| x-intercept | set f(x)=0: x = −b/m |

**Exercise 4 assignments (from graph):**

| Curve | Function | Why |
|-------|----------|-----|
| A | f3(x) = 0.5x + 1 | gentle positive slope, crosses y-axis at 1 |
| B | f2(x) = 3x + 3 | steep positive slope, crosses y-axis at 3 |
| C | f1(x) = −x + 2 | negative slope (goes down), crosses (2,0) and (0,2) |
| D | f4(x) = 2 | horizontal line at y=2 |

---

### Exponential Functions: e^x and e^(−x)

e = 2.71828... (Euler's number)

| Function | Shape | Behaviour |
|----------|-------|-----------|
| e^x | grows right | near 0 for x≪0, grows fast for x≫0 |
| e^(−x) | decays right | large for x≪0, near 0 for x≫0 |
| c · e^x | scale vertically | larger c = taller; negative c = flipped below x-axis |

**Key values:** e^0 = 1, e^1 ≈ 2.72, e^(−1) ≈ 0.37

### Logarithm: ln(x) = log_e(x)

- Only defined for x > 0
- ln(1) = 0, ln(e) = 1
- Grows slowly (inverse of e^x)
- ln(x) → −∞ as x → 0⁺

**Exercise 5 assignments (from graph):**

| Curve | Function | Why |
|-------|----------|-----|
| A | f1(x) = 0.5e^(−x) | positive, decays from left; at x=−2: ≈3.7 |
| B | f4(x) = 0.5e^x | positive, grows to right; mirror of A |
| C | f2(x) = −0.5e^(−x) | negative, large magnitude on left; mirror of A below x-axis |
| D | f6(x) = −0.5e^x | negative, grows in magnitude to right; mirror of B below x-axis |

The 4 curves form a symmetric pattern: A↔B (mirror across y-axis), C↔D (mirror across y-axis), A↔C (mirror across x-axis).

---

## Distribution Comparison Table

| Distribution | Notation | X values | pdf f(k) | E(X) | Var(X) | Use case |
|---|---|---|---|---|---|---|
| Bernoulli | B(1,p) | 0, 1 | p^k·(1-p)^(1-k) | p | p(1-p) | single trial |
| Binomial | B(n,p) | 0..n | C(n,k)·p^k·(1-p)^(n-k) | np | np(1-p) | n independent trials |
| Geometric | Geo(p) | 1,2,3... | p·(1-p)^(k-1) | 1/p | (1-p)/p² | wait for first success |
| Poisson | Poi(λ) | 0,1,2... | e^(-λ)·λ^k/k! | λ | λ | rare events per time |
| Hypergeometric | H(N,M,n) | 0..min(n,M) | C(M,k)·C(N-M,n-k)/C(N,n) | nM/N | — | without replacement |

---

## R Code Summary

```r
# GEOMETRIC (Geo0 in R — number of failures before first success)
dgeom(k-1, prob=p)        # P(X=k) in Geo1
pgeom(k-1, prob=p)        # P(X<=k) in Geo1
1 - pgeom(k-1, prob=p)    # P(X>k) in Geo1

# POISSON
dpois(k, lambda=lam)       # P(X=k)
ppois(k, lambda=lam)       # P(X<=k)
1 - ppois(k, lambda=lam)   # P(X>k)
# Scaling: 10-minute window
1 - ppois(2, lambda=3*10)  # → ~1.0

# HYPERGEOMETRIC — dhyper(x, m, n, k)
# m = successes in population, n = failures in population, k = sample size
dhyper(x, m=M, n=N-M, k=n)   # P(X=x)
phyper(x, m=M, n=N-M, k=n)   # P(X<=x)
sum(dhyper(3:6, m=6, n=43, k=6))  # P(X>=3) for Lotto
```

---

## Key Connections to Fraud/Risk

**Geometric — time to first fraud detection:**  
If p = 0.1 (10% chance a review catches fraud), E(X) = 10 reviews until first catch. P(X > 20) = 0.9^20 ≈ 12% chance the fraudster survives 20 reviews.

**Poisson — fraud events per hour:**  
If a fraud team receives 2 fraud alerts per hour (λ=2), Poi(2) models the count. P(X=0) = e^(-2) ≈ 13.5% chance of a quiet hour. Scale to 8-hour shift: Poi(16) — expect 16 alerts.

**Hypergeometric — sampling fraud in a batch:**  
Audit n=50 transactions from a batch of N=1000, where M=20 are fraudulent (unknown). Expected catches: E(X) = 50·20/1000 = 1 fraud detected. This is exactly hypergeometric sampling without replacement.
