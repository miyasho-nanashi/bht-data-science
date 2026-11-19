# Mathematical Models — Week 6 Lecture Notes
**Course:** Mathematical Models  
**Instructor:** Prof. Dr. Marlene Müller  
**Date:** Tuesday, November 10, 2026  
**Topics:** Advanced Binomial Coefficients · Sum Formulas · Random Variables & Expected Value

---

## Part 1: Advanced Binomial Coefficients

### Pascal's Identity (the key tool)

**C(n,k) + C(n,k-1) = C(n+1,k)**

This says: the number of ways to choose k from n+1 items equals (choose k from n) + (choose k-1 from n).  
Think of it as: either the new (n+1)th item is included → need k-1 more from n, or it's excluded → need k from n.

**Symmetry Rule:** C(n,k) = C(n, n-k)  
"Choosing k to include" = "choosing n-k to exclude"

### Worked Example — Simplifying Ratios

**Problem 1:** C(26,13) / C(25,12) = ?

Step 1 — Apply Pascal's to numerator:  
C(26,13) = C(25,12) + C(25,13)

Step 2 — Apply symmetry to C(25,13):  
C(25,13) = C(25, 25-13) = C(25,12)

Step 3 — Substitute:  
C(26,13) = C(25,12) + C(25,12) = **2 · C(25,12)**

**Result: C(26,13) / C(25,12) = 2**

---

**Problem 2:** C(2025,1012) / C(2026,1013) = ?

Apply Pascal's to denominator: C(2026,1013) = C(2025,1012) + C(2025,1013)  
Apply symmetry: C(2025,1013) = C(2025,1012)  
So C(2026,1013) = 2·C(2025,1012)

**Result: C(2025,1012) / C(2026,1013) = 1/2**

---

**Problem 3:** [C(2026,1999) + C(2026,2000)] / C(2027,2000) = ?

Numerator is exactly Pascal's Identity: C(2026,1999) + C(2026,2000) = C(2027,2000)

**Result: 1**

---

## Part 2: Stirling's Approximation

For large n, factorial becomes impossible to compute exactly. Stirling's formula approximates it:

**n! ≈ √(2πn) · (n/e)^n**

where π = 3.14159... and e = 2.71828...

### Key R finding: overflow at n = 171

```r
n <- c(1, 5, 10, 50, 100, 150, 170, 171)
factorial(n)   # gives Inf at n = 171
# gamma(n+1) = n! — same overflow point

# Stirling comparison:
stirling <- sqrt(2*pi*n) * (n/exp(1))^n
```

| n   | factorial(n)      | Stirling          |
|-----|-------------------|-------------------|
| 1   | 1.000e+00         | 9.221e-01         |
| 10  | 3.629e+06         | 3.599e+06         |
| 100 | 9.333e+157        | 9.325e+157        |
| 170 | 7.257e+306        | 7.254e+306        |
| 171 | **Inf**           | **Inf**           |

Stirling accuracy improves as n grows — at n=100 it's already within 0.1%.  
For very large n: use `lfactorial(n)` = log(n!) to stay within numeric range.

---

## Part 3: Sum Formulas

### Gauss' Sum Formula (the most useful)

**Σᵢ₌₁ⁿ i = n(n+1)/2**

Classic story: 9-year-old Gauss summed 1+2+...+100 = 5050 instantly, pairing 1+100=101, 2+99=101, etc., giving 50 pairs.

### Geometric Series

**Σⱼ₌₀ⁿ rʲ = (rⁿ⁺¹ - 1) / (r - 1)**

Example: Σⱼ₌₀¹⁰ 2ʲ = (2¹¹ - 1) / (2-1) = 2047 - 1 = **2047**

### Worked Exercise 3 Solutions

**(a) Σⱼ₌₀¹⁰ 2ʲ = 2047**  
Geometric series with r=2, n=10: (2¹¹-1)/(2-1) = 2048-1 = 2047

**(b) Σⱼ₌₄¹⁰ (j-2) = 35**  
Split: Σⱼ₌₄¹⁰ j - Σⱼ₌₄¹⁰ 2  
= [Σⱼ₌₁¹⁰ j - (1+2+3)] - 2×7  
= [55 - 6] - 14 = 49 - 14 = **35**

**Σⱼ₌₄⁸⁰ (j-2) = 3080**  
Substitute j' = j-2 → becomes Σⱼ'₌₂⁷⁸ j' = [78·79/2] - 1 = 3081 - 1 = **3080**

**(c) Σₖ₌₁²⁰⁰ 1/k ... wait — Σₖ₌₁²ⁿ 1^k**  
Key: 1^k = 1 for all k.  
So Σₖ₌₁²ⁿ 1 = **2n**  
(The superscript k means "1 to the power k", not "1/k".)

**(d) Alternating sum Σₖ₌₁ⁿ (-1)^k**  
Pattern: -1+1-1+1... = **0 if n even, -1 if n odd**  
- n=99 (odd): result = **-1**  
- n=100 (even): result = **0**

**(e) Σⱼ₌ₖ²ᵏ j = 3k(k+1)/2** (using Gauss twice)  
= Σⱼ₌₁²ᵏ j - Σⱼ₌₁ᵏ⁻¹ j = 2k(2k+1)/2 - (k-1)k/2 = 3k(k+1)/2

For k=100 (j from 100 to 200): 3·100·101/2 = **15150**

**(f) Σⱼ₌ₖ²ᵏ k = (k+1)·k** (constant k summed k+1 times)  
Number of terms = 2k - k + 1 = k+1 terms, each equal to k.  
Result: **(k+1)·k**

---

## Part 4: Random Variables (New Topic)

### What is a Random Variable?

A **random variable (RV) X** maps outcomes of a random experiment to real numbers:  
X: Ω → ℝ

Before it was: "event A happened or didn't"  
Now: "the result is a number we can calculate with"

**Example:** Toss a die → X = face value → X can be 1,2,3,4,5,6  
Instead of saying "event {5 appeared}", we say "P(X=5)"

**Two types:**
- **Discrete RV:** countable set of values (die, number of fraud cases per hour)
- **Continuous RV:** any real value in a range (time until fraud detected)  
  *(continuous covered in later weeks)*

---

### Probability Density Function (pdf) for Discrete RV

**f(x) = P(X = x)**

This is actually called a **probability mass function** in English, but the course uses "pdf".

**Properties:**
1. f(x) ≥ 0 for all x
2. Σₓ f(x) = 1 (all probabilities sum to 1)
3. f(x) = 0 for any x not in the value set

**Example — Non-fair die from class:**

| x    | 1    | 2    | 3    | 4    | 5    | 6    |
|------|------|------|------|------|------|------|
| f(x) | 1/5  | 1/6  | 2/15 | 2/15 | 1/6  | 1/5  |

Verify: 1/5 + 1/6 + 2/15 + 2/15 + 1/6 + 1/5 = 3/15 + 2.5/15 + 2/15 + 2/15 + 2.5/15 + 3/15 = 15/15 = **1** ✓

---

### Cumulative Distribution Function (CDF)

**F(x) = P(X ≤ x) = Σ_{t ≤ x} f(t)**

The CDF accumulates probability up to and including x.

**Key properties:**
- F(x) is non-decreasing (probability can only increase as x grows)
- For discrete RV: F(x) is a staircase (jumps at each value)
- F(-∞) = 0, F(+∞) = 1

**Translating probability expressions:**

| Expression | Using pdf | Using CDF |
|------------|-----------|-----------|
| P(X = x) | f(x) | F(x) - F(x-) [jump size] |
| P(X ≤ x) | Σ_{t≤x} f(t) | F(x) |
| P(X < x) | Σ_{t<x} f(t) | F(x-1) [for integer RV] |
| P(X > x) | 1 - F(x) | 1 - F(x) |
| P(X ∈ {a,b,c}) | f(a)+f(b)+f(c) | add specific values |

**Example calculations with the non-fair die:**

P(X = 6) = f(6) = **1/5 = 0.2**

P(X ≤ 3) = f(1)+f(2)+f(3) = 1/5 + 1/6 + 2/15 = 6/30 + 5/30 + 4/30 = **15/30 = 0.5**

P(X < 3) = f(1)+f(2) = 1/5 + 1/6 = 6/30 + 5/30 = **11/30 ≈ 0.367**

P(X > 3) = f(4)+f(5)+f(6) = 2/15 + 1/6 + 1/5 = 4/30 + 5/30 + 6/30 = **15/30 = 0.5**

P(X ∈ {1,3,5}) = f(1)+f(3)+f(5) = 1/5 + 2/15 + 1/6 = 6/30 + 4/30 + 5/30 = **15/30 = 0.5**

*Note: This die is symmetric — P(X≤3) = P(X>3) = 0.5, and oddly also P(X∈{1,3,5}) = 0.5*

---

### Expected Value E(X)

**E(X) = Σₓ x · f(x)**

The expected value is the **probability-weighted average** of all possible values.  
Think of it as: "if you ran this experiment millions of times, what would the average result be?"

**How to remember:** Each value x gets multiplied by its probability f(x) → weighted sum

**Example — non-fair die:**
E(X) = 1·(1/5) + 2·(1/6) + 3·(2/15) + 4·(2/15) + 5·(1/6) + 6·(1/5)  
= 0.2 + 0.333 + 0.4 + 0.533 + 0.833 + 1.2 = **3.5**

Same as a fair die — the asymmetry cancels out.

---

### Worked Example — Finding Unknown pdf (Exercise 5)

**Problem:** X takes values 4, 6, 12.  
Given: P(X=4 ∪ X=6) = 0.75 and E(X) = 7. Find f(4), f(6), f(12).

**Step 1 — Set up variables:**  
Let p = f(4), q = f(6), r = f(12)

**Step 2 — Write the equations:**
1. p + q + r = 1  (probabilities sum to 1)
2. p + q = 0.75  (given: P(X=4 or X=6) — these are disjoint events, so just add)
3. 4p + 6q + 12r = 7  (definition of E(X))

**Step 3 — Solve:**  
From (1) and (2): r = 1 - 0.75 = **0.25**

Substitute r into (3): 4p + 6q + 12(0.25) = 7  
→ 4p + 6q = 4  → 2p + 3q = 2

From (2): p = 0.75 - q  
→ 2(0.75-q) + 3q = 2  
→ 1.5 - 2q + 3q = 2  
→ q = 0.5 → p = 0.75 - 0.5 = **0.25**

**Result:**

| x    | 4    | 6    | 12   |
|------|------|------|------|
| f(x) | 0.25 | 0.50 | 0.25 |

**Verify E(X):** 4(0.25) + 6(0.5) + 12(0.25) = 1 + 3 + 3 = **7** ✓

---

## Key Connections to Fraud/Risk

**Random Variables — fraud scores as RVs:**  
Your fraud score output is a random variable X. Instead of "the account is fraudulent", we say X = {risk score} and work with P(X > 0.8) = P(high risk).

**E(X) — expected loss calculation:**  
E(loss) = Σ (loss_amount) · P(fraud type = that amount)  
This is exactly how expected fraud loss per transaction is computed — weight each scenario by its probability.

**pdf of fraud signals:**  
If X = "number of velocity flags triggered", f(x) = P(X=x) describes how often exactly x flags fire. The shape of this distribution tells you whether your signal has high or low variance.

**CDF for thresholds:**  
P(X ≤ threshold) = F(threshold) = false negative rate if you only action above threshold.  
P(X > threshold) = 1 - F(threshold) = your action rate.

---

## R Code (from class)

```r
# Stirling's approximation comparison
n <- c(1, 5, 10, 50, 100, 150, 170, 171)
stirling <- sqrt(2*pi*n) * (n/exp(1))^n
cbind(n, factorial=factorial(n), stirling)
# factorial(171) = Inf — overflow

# For large n, use log scale:
lfactorial(170)  # log(170!) — stays finite
exp(lfactorial(5))  # = 120 = 5!

# Gamma function alternative: gamma(n+1) = n!
gamma(6)   # = 120 = 5!
# Same overflow: gamma(172) = Inf

# Sum formula verification
sum(2^(0:10))   # = 2047 = Σ 2^j for j=0 to 10
sum(4:10 - 2)   # = 35 = Σ(j-2) for j=4 to 10

# Non-fair die probabilities
f <- c(1/5, 1/6, 2/15, 2/15, 1/6, 1/5)
sum(f)          # = 1 (verify)
sum(f[1:3])     # P(X<=3) = 0.5
1 - sum(f[1:3]) # P(X>3) = 0.5
```
