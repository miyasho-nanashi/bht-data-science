# Mathematical Models — Week 9 Lecture Notes
**Course:** Mathematical Models  
**Instructor:** Prof. Dr. Marlene Müller  
**Date:** Tuesday, December 1, 2026  
**Note:** Self-study week (professor ill). Topic: Continuous Random Variables — Uniform Distribution.

---

## From Discrete to Continuous

So far, all distributions (Binomial, Geometric, Poisson…) were **discrete** — X takes a countable list of values {0, 1, 2, …}.

A **continuous** random variable can take any value in an interval — for example, any real number between 3 and 5.

Key difference:

| Discrete | Continuous |
|----------|------------|
| P(X = k) = f(k) > 0 | P(X = any single point) = **0** |
| Σ f(x) = 1 | ∫ f(x) dx = 1 |
| Sum for E(X), probabilities | Integrate for E(X), probabilities |
| CDF: F(k) = Σ_{x≤k} f(x) | CDF: F(x) = ∫_{−∞}^{x} f(t) dt |

For continuous RVs, **probability = area under the curve** of f(x).

---

## Uniform Distribution U[a, b]

### What it models

Every value in the interval [a, b] is equally likely. Classic example: pick a random point on a line segment.

**X ~ U[a, b]**, X can take any value in [a, b]

### pdf

**f(x) = 1/(b−a)** for a ≤ x ≤ b, and 0 otherwise

The pdf is a horizontal line — a rectangle. Height = 1/(b−a), width = (b−a), so area = 1. ✓

### CDF

**F(x) = P(X ≤ x) = (x−a) / (b−a)** for a ≤ x ≤ b

Rises linearly from 0 (at x=a) to 1 (at x=b).

### Key formulas

**E(X) = (a + b) / 2** — midpoint of the interval  
**Var(X) = (b−a)² / 12**  
**SD(X) = (b−a) / √12**

---

## Calculating Probabilities

For continuous RVs, P(c ≤ X ≤ d) = area of rectangle between c and d:

**P(c ≤ X ≤ d) = (d − c) · f(x) = (d − c) / (b − a)**

Or equivalently: **F(d) − F(c)**

---

## Worked Example — X ~ U[3, 5]

(From the R self-study file.)

a = 3, b = 5 → f(x) = 1/(5−3) = 0.5 everywhere on [3, 5]

**P(3.75 ≤ X ≤ 4.5):**

**By hand (area):**  
Width = 4.5 − 3.75 = 0.75  
Height = 0.5  
Area = 0.75 × 0.5 = **0.375**

**Using CDF:**  
F(4.5) − F(3.75) = (4.5−3)/2 − (3.75−3)/2 = 1.5/2 − 0.75/2 = 0.75 − 0.375 = **0.375** ✓

```r
## By hand (rectangle area)
0.5 * 4.5 - 0.5 * 3.75     # → 0.375

## Using punif (CDF)
punif(4.5, min=3, max=5) - punif(3.75, min=3, max=5)   # → 0.375
punif(4.5, 3, 5) - punif(3.75, 3, 5)                   # same, shorter form
```

---

## R Functions for Uniform Distribution

Same d/p/q/r system as all other distributions:

| Function | What it does |
|----------|-------------|
| `dunif(x, min, max)` | pdf value: f(x) = 1/(max−min) for x in range, else 0 |
| `punif(x, min, max)` | CDF: P(X ≤ x) |
| `qunif(p, min, max)` | Quantile: x such that P(X ≤ x) = p |
| `runif(n, min, max)` | Generate n random values from U[min, max] |

```r
# pdf — constant 0.5 everywhere in [3,5]
curve(dunif(x, 3, 5), from=1, to=7, col="darkred", lwd=2)

# CDF — straight line from 0 to 1
curve(punif(x, 3, 5), from=1, to=7, col="darkred", lwd=2)
```

**What the graphs look like:**
- pdf: flat horizontal line at height 0.5 between x=3 and x=5; zero everywhere else (a rectangle)
- CDF: flat at 0 until x=3, then rises as a straight diagonal line to 1 at x=5, then flat at 1

---

## Distribution Table (Updated)

| Distribution | Notation | Type | E(X) | Var(X) |
|---|---|---|---|---|
| Bernoulli | B(1,p) | Discrete | p | p(1-p) |
| Binomial | B(n,p) | Discrete | np | np(1-p) |
| Geometric | Geo(p) | Discrete | 1/p | (1-p)/p² |
| Poisson | Poi(λ) | Discrete | λ | λ |
| Hypergeometric | H(N,M,n) | Discrete | nM/N | — |
| **Uniform** | **U[a,b]** | **Continuous** | **(a+b)/2** | **(b−a)²/12** |
