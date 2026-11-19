# Mathematical Models — Week 5 Lecture Notes
**Course:** Mathematical Models  
**Instructor:** Prof. Dr. Marlene Müller  
**Date:** Tuesday, November 3, 2026  
**Topics:** Total Probability & Bayes' Theorem · Combinatorics

---

## Part 1: Law of Total Probability & Bayes' Theorem

### Setup: Partitioning the Sample Space

Events A1, A2, ..., An form a **partition** of Ω when:
- They are **pairwise disjoint**: Aᵢ ∩ Aⱼ = ∅ for i ≠ j
- They **cover everything**: A1 ∪ A2 ∪ ... ∪ An = Ω

Any event B can be broken into disjoint pieces: B = (B∩A1) ∪ (B∩A2) ∪ ... ∪ (B∩An)

### Law of Total Probability

**P(B) = Σᵢ P(B|Aᵢ) · P(Aᵢ)**

Sum all conditional probabilities × their weights (marginal probabilities).

### Bayes' Formula

**P(Aₖ|B) = P(B|Aₖ) · P(Aₖ) / P(B)**

Where P(B) comes from the Law of Total Probability.  
Full form: P(Aₖ|B) = P(B|Aₖ)·P(Aₖ) / Σᵢ P(B|Aᵢ)·P(Aᵢ)

**What it does:** You know P(D|X) — "defect rate given machine X" — and want P(X|D) — "given it's defective, which machine made it?" Bayes flips the conditional.

### Worked Example: 3-Machine Factory

3 machines X, Y, Z produce items:
- P(X) = 0.5, P(D|X) = 0.03
- P(Y) = 0.3, P(D|Y) = 0.04
- P(Z) = 0.2, P(D|Z) = 0.05

**(1) Total defect rate P(D):**
P(D) = P(D|X)·P(X) + P(D|Y)·P(Y) + P(D|Z)·P(Z)
     = 0.03×0.5 + 0.04×0.3 + 0.05×0.2
     = 0.015 + 0.012 + 0.010
     = **0.037** (3.7%)

**(2) P(X|D) — given defective, probability it came from X:**
P(X|D) = P(D|X)·P(X) / P(D) = (0.03 × 0.5) / 0.037 = 0.015/0.037 ≈ **0.4054**

### Sum Notation Σ
Σ from i=1 to n means "add up the expression for each i":
- Σᵢ P(B|Aᵢ)·P(Aᵢ) — think of it as a for-loop over i from 1 to n
- Analogous: Π for products, ∪ for unions, ∩ for intersections

---

## Part 2: Combinatorics

### Factorial

**n! = 1 · 2 · 3 · ... · n** for n ∈ ℕ, and **0! = 1**

Examples: 1!=1, 2!=2, 3!=6, 5!=120

In R: `factorial(n)` or `gamma(n+1)` (Gamma function: γ(n+1) = n!)  
For large n: use `lfactorial(n)` = log(n!) to avoid Inf

### Binomial Coefficient

**C(n,k) = n! / (k! · (n-k)!)** for n ∈ ℕ₀, 0 ≤ k ≤ n

In R: `choose(n, k)`

**Binomial Theorem:** (a+b)ⁿ = Σₖ₌₀ⁿ C(n,k) · aⁿ⁻ᵏ · bᵏ

Example: (a+b)² = C(2,0)a² + C(2,1)ab + C(2,2)b² = a² + 2ab + b²

### The 4 Combinatorial Cases (Urn Model)

Scenario: pick k=2 items from n=4 items {a, b, c, d}

| Case | Replacement | Order | Formula | n=4,k=2 |
|------|------------|-------|---------|---------|
| (1)  | Without    | Matters | P(n,k) = n!/(n-k)! | 4·3 = **12** |
| (2)  | With       | Matters | n^k | 4² = **16** |
| (3)  | Without    | Doesn't | C(n,k) = n!/(k!(n-k)!) | C(4,2) = **6** |
| (4)  | With       | Doesn't | C(n+k-1, k) | C(5,2) = **10** |

**Key distinction:**
- **Permutation** = order matters (ab ≠ ba)
- **Combination** = order doesn't matter (ab = ba)

Case (1) vs (2): (1) removes from pool after picking (no repeats), (2) puts item back (repeats allowed)
Case (3) = case (1) ÷ k! because k! = number of orderings of k items
Case (4) = case (3) but diagonal (same item twice) is allowed: C(n+k-1, k)

### Full Permutation — Case (5)
P(n,n) = n!/(n-n)! = n!/0! = **n!**

"Arrange all n items in order" — e.g. arrange {a,b,c,d}: 4! = 24 ways

### Multiset Permutation — Case (6)
Permutation of n items where **some items are identical**:

n! / (m1! · m2! · ... · mk!)

where m1, m2, ..., mk = counts of each repeated element.

**Example:** n=8 items: 3×● + 2×● + 2×● + 1×● (3+2+2+1=8)
→ 8! / (3! · 2! · 2! · 1!) = 40320 / (6·2·2·1) = 40320/24 = **1680 arrangements**

---

## R Code (from class)

```r
factorial(5)       # 120
factorial(0)       # 1
factorial(200)     # Inf — too large for R

gamma(5+1)         # = factorial(5) = 120

lfactorial(5)      # = log(120) — use for large n
lgamma(5+1)        # same
exp(lfactorial(5)) # = 120

choose(4, 2)       # = 6
factorial(4) / (factorial(2)*factorial(2))  # same = 6

choose(6, 0:6)     # all binomial coefficients for (a+b)^6
                   # → 1 6 15 20 15 6 1
```

---

## Key Connections to Fraud/Risk

**Total Probability — fraud rate across channels:**
P(fraud) = P(fraud|mobile)·P(mobile) + P(fraud|web)·P(web) + P(fraud|api)·P(api)
Exactly what you compute when aggregating segment-level fraud rates to a global rate.

**Bayes — fraud signal interpretation:**
Given a positive fraud signal (e.g. velocity check fired), what's P(actually fraud)?
→ P(fraud|signal fired) = P(signal|fraud)·P(fraud) / P(signal)
This is why a 95% accurate rule on a 1%-prevalence population still has poor precision.

**Combinatorics — counting fraud patterns:**
"How many unique device fingerprint combinations exist?" → C(n,k) or n^k depending on model.
"How many ways can 3 accounts be linked across 10 risk signals?" → permutations/combinations.
