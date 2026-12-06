# Statistical Computing — Week 8: Properties of Estimators

**Course:** Statistical Computing | **Lecturer:** Prof. Dr. Ulrike Grömping  
**Date:** 2026-11-25 (Week 8)  
**Exercise covered:** Exercise 08b (Properties of estimators)  
**Exam relevance:** HIGH — prerequisite exam Dec 9, final exam Feb 3

---

## The Big Idea

An **estimator** is a formula you apply to your sample to guess some unknown population quantity (the **estimand**). Different estimators for the same thing can have different quality properties. This exercise teaches you how to evaluate them.

> **Fraud analogy:** Suppose you want to estimate the true fraud rate on eBay (the estimand). You could use: the fraud rate in your sample, or a tweaked version that adjusts for small sample bias. Each is an estimator. How do you know which is better? You check: is it biased? How spread out is it? Does it get better with more data?

---

## Part 1: Reference Sheet — All 9 Rules

Assume: X₁, X₂, ..., Xₙ are i.i.d. from a distribution with mean µ and variance σ².

**Rule 1 — The sample mean X̄:**
> E(X̄) = µ &nbsp;&nbsp;&nbsp;&nbsp; Var(X̄) = σ²/n

**Rule 2 — Linearity of expectation (applies to linear functions only):**
> E(a + bX) = a + b·E(X) &nbsp;&nbsp;&nbsp; ← works  
> E(1/X) ≠ 1/E(X) &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ← DOES NOT work

**Rule 3 — Variance of a sum of independent terms:**
> Var(X₁ + X₂) = Var(X₁) + Var(X₂)

**Rule 4 — Variance under linear transformation:**
> Var(a + bX) = b² · Var(X)

**Rule 5 — Bias:**
> bias(θ̂; θ) = E(θ̂) − θ  
> If bias = 0 → **unbiased**  
> If bias → 0 as n → ∞ → **asymptotically unbiased**

**Rule 6 — Standard error:**
> SE(θ̂) = √Var(θ̂)  ← just the standard deviation of the estimator

**Rule 7 — MSE:**
> MSE(θ̂; θ) = bias(θ̂; θ)² + Var(θ̂)

**Rule 8 — Consistency (via MSE):**
> If MSE(θ̂; θ) → 0 as n → ∞ → θ̂ is **consistent** for θ

**Rule 9 — Consistency carries through continuous functions:**
> If θ̂ is consistent for θ, and g is continuous at θ, then g(θ̂) is consistent for g(θ)

---

## Part 2: What to Check for Every Estimator

Work through these properties **in order** for every estimator on the exam:

| Step | Property | Formula | Question to answer |
|------|----------|---------|-------------------|
| 1 | Expected value | E(θ̂) = ? | Use rules 1–2 |
| 2 | Bias | E(θ̂) − θ | Zero? Approaches zero as n→∞? |
| 3 | Variance | Var(θ̂) = ? | Use rules 3–4 |
| 4 | Standard error | √Var(θ̂) | Just the sqrt |
| 5 | MSE | bias² + Var | Combine steps 2+3 |
| 6 | Consistency | MSE → 0? | Both bias² and Var must go to 0 |

> **For nonlinear functions:** You cannot compute E or Var directly. Skip to Rule 9 for consistency.

---

## Part 3: Exercise 1 — µ̂ = X̄ + 0.001

**What is being estimated?** µ (the population mean)  
**The estimator:** Add a tiny constant 0.001 to the sample mean

### Step 1 — Expected value

E(X̄ + 0.001) = E(X̄) + 0.001 = **µ + 0.001**

(Using Rule 2: E is linear, so the constant 0.001 just carries through)

### Step 2 — Bias

bias = E(µ̂) − µ = (µ + 0.001) − µ = **0.001**

- **Unbiased?** No — bias = 0.001 ≠ 0
- **Asymptotically unbiased?** No — the bias is 0.001 for ALL values of n, it never shrinks to zero

### Step 3 — Variance

Var(X̄ + 0.001) = Var(X̄) = **σ²/n**

(Adding a constant never changes variance — Rule 4 with b=1: Var(a + 1·X̄) = 1²·Var(X̄) = σ²/n)

### Step 4 — Standard error

SE = √(σ²/n) = **σ/√n**

### Step 5 — MSE

MSE = bias² + Var = (0.001)² + σ²/n = **0.000001 + σ²/n**

### Step 6 — Consistency

As n → ∞:
- σ²/n → 0 ✓
- But (0.001)² = 0.000001 stays fixed ✗

MSE → 0.000001 ≠ 0 → **NOT consistent**

### Summary Table — Estimator 1

| Property | Value | Verdict |
|----------|-------|---------|
| E(µ̂) | µ + 0.001 | — |
| Bias | 0.001 | Biased |
| Asymp. unbiased? | Bias = 0.001 for all n | No |
| Var(µ̂) | σ²/n | Shrinks with n |
| SE | σ/√n | — |
| MSE | 0.000001 + σ²/n | Approaches 0.000001 |
| Consistent? | MSE → 0.000001 ≠ 0 | **Not consistent** |

> **Intuition:** Even with infinite data, this estimator always overshoots the true µ by 0.001. The variance disappears, but the bias stays permanently. No amount of data can fix a constant bias.

---

## Part 4: Exercise 2 — µ̂ = X̄ · (n−1)/(n+1)

**What is being estimated?** µ (the population mean)  
**The estimator:** Multiply the sample mean by a shrinkage factor (n−1)/(n+1)

Note: (n−1)/(n+1) is always slightly less than 1, so this estimator always slightly undershoots X̄.

### Step 1 — Expected value

Let c = (n−1)/(n+1) for clarity.

E(X̄ · c) = c · E(X̄) = c · µ = **µ · (n−1)/(n+1)**

(Rule 2: E(bX) = b·E(X), here b = c is a constant for given n)

### Step 2 — Bias

bias = E(µ̂) − µ = µ · (n−1)/(n+1) − µ

Factor out µ:

= µ · [(n−1)/(n+1) − 1]

= µ · [(n−1 − (n+1)) / (n+1)]

= µ · [(n−1−n−1) / (n+1)]

= µ · [−2/(n+1)]

= **−2µ/(n+1)**

- **Unbiased?** No (unless µ = 0)
- **Asymptotically unbiased?** As n → ∞: −2µ/(n+1) → 0 → **Yes, asymptotically unbiased**

The bias shrinks as n grows — the estimator gets closer to unbiased with more data.

### Step 3 — Variance

Var(X̄ · c) = c² · Var(X̄) = [(n−1)/(n+1)]² · σ²/n

= **(n−1)² · σ² / [n · (n+1)²]**

### Step 4 — Standard error

SE = [(n−1)/(n+1)] · σ/√n

### Step 5 — MSE

MSE = bias² + Var

= [2µ/(n+1)]² + (n−1)²·σ²/[n·(n+1)²]

= **4µ²/(n+1)² + (n−1)²·σ²/[n·(n+1)²]**

### Step 6 — Consistency

As n → ∞, examine each term:

**Term 1:** 4µ²/(n+1)² → 0 ✓ (n+1)² grows faster than the constant 4µ²

**Term 2:** (n−1)²·σ²/[n·(n+1)²] ≈ n²·σ²/[n·n²] = σ²/n → 0 ✓

Both terms → 0, so MSE → 0 → **Consistent** ✓

### Summary Table — Estimator 2

| Property | Value | Verdict |
|----------|-------|---------|
| E(µ̂) | µ(n−1)/(n+1) | — |
| Bias | −2µ/(n+1) | Biased (for µ ≠ 0) |
| Asymp. unbiased? | Bias → 0 as n → ∞ | **Yes** |
| Var(µ̂) | (n−1)²σ²/[n(n+1)²] | Shrinks with n |
| MSE | 4µ²/(n+1)² + (n−1)²σ²/[n(n+1)²] | → 0 |
| Consistent? | MSE → 0 | **Yes** |

> **Intuition:** With small n, the factor (n−1)/(n+1) pulls the estimate down from X̄. As n grows, (n−1)/(n+1) → 1 and the shrinkage disappears. Eventually the estimator behaves exactly like X̄ — which is consistent.

---

## Part 5: Exercise 3 — 1̂/µ = 1/X̄

**What is being estimated?** 1/µ (the reciprocal of the population mean)  
**The estimator:** Take the reciprocal of the sample mean

> **This is a nonlinear function of X̄** — the rules of expectation do NOT apply directly.

### Step 1 — Expected value

**Cannot be computed** without knowing the full distribution of X.

Rule 2 says: E carries over to linear functions, NOT to nonlinear ones.

E(1/X̄) ≠ 1/E(X̄) = 1/µ in general.

### Step 2 — Bias

**Cannot be determined exactly.** We cannot state whether it's unbiased or compute the bias.

### Step 3 — Variance

**Cannot be determined exactly.** Would require E[(1/X̄)²], which we can't compute from just µ and σ².

### Step 4–5 — SE and MSE

**Cannot be determined exactly.**

### Step 6 — Consistency

Apply **Rule 9** instead:

1. X̄ is consistent for µ (we know this: Var(X̄) = σ²/n → 0, so MSE → 0)
2. g(x) = 1/x is continuous at x = µ **provided µ ≠ 0**
3. By Rule 9: **1/X̄ is consistent for 1/µ** ✓

This is the whole point of Rule 9 — it lets you prove consistency for nonlinear functions even when you can't compute exact bias or variance.

### Summary Table — Estimator 3

| Property | Value | Verdict |
|----------|-------|---------|
| E(1/X̄) | Cannot determine | — |
| Bias | Cannot determine | — |
| Asymp. unbiased? | Cannot determine | — |
| Var(1/X̄) | Cannot determine | — |
| MSE | Cannot determine | — |
| Consistent? | Yes, by Rule 9 | **Yes (if µ ≠ 0)** |

> **Why Rule 9 works:** X̄ gets arbitrarily close to µ as n grows. Since 1/x is a smooth, continuous function near µ, once X̄ ≈ µ, then 1/X̄ ≈ 1/µ. No discontinuities, no jumps — the closeness transfers through the function.

---

## Part 6: Side-by-Side Comparison

| Property | µ̂ = X̄ + 0.001 | µ̂ = X̄·(n−1)/(n+1) | 1̂/µ = 1/X̄ |
|----------|----------------|---------------------|------------|
| Estimand | µ | µ | 1/µ |
| Unbiased? | No (bias = 0.001) | No (bias = −2µ/(n+1)) | Unknown |
| Asymp. unbiased? | **No** (bias constant) | **Yes** (bias → 0) | Unknown |
| Consistent? | **No** (MSE → 0.000001) | **Yes** | **Yes** (Rule 9) |
| Why/why not | Constant bias survives | Both bias and var → 0 | Rule 9 + continuity |

---

## Part 7: Exam Prep — Checklist

For the Dec 9 prerequisite exam and Feb 3 final:

- [ ] State the formula for bias: bias(θ̂; θ) = E(θ̂) − θ
- [ ] State the formula for MSE: MSE = bias² + Var(θ̂)
- [ ] Know that adding a constant to X̄ doesn't change the variance
- [ ] Know how to apply Rule 4: Var(bX̄) = b²·Var(X̄) = b²·σ²/n
- [ ] Know when an estimator is NOT consistent: when bias doesn't → 0 (even if variance does)
- [ ] Know that for nonlinear functions, expected value rules DON'T apply directly
- [ ] Know how to use Rule 9 to show consistency for nonlinear functions
- [ ] Be able to work through Exercises 1–3 from scratch on paper

### Key algebra pattern to memorize

When simplifying µ · [(n−1)/(n+1) − 1]:

```
(n−1)/(n+1) − 1 = (n−1)/(n+1) − (n+1)/(n+1)
                 = (n−1−n−1)/(n+1)
                 = −2/(n+1)
```

So bias = −2µ/(n+1) → 0 as n → ∞.
