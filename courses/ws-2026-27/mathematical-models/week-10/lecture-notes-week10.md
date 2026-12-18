# Mathematical Models — Week 10 Lecture Notes
**Course:** Mathematical Models  
**Instructor:** Prof. Dr. Marlene Müller  
**Date:** Tuesday, December 8, 2026  
**Topics:** Functions (Domain, Image, Invertibility) · Differentiation Rules · Higher-Order Derivatives · Optimization · pdf = F′(x) (Uniform & Exponential Distributions)

---

## Part 1: Functions — Domain, Image, Invertibility

### Key concepts

| Term | Definition | Example |
|------|-----------|---------|
| **Domain** | All valid input values (x) | f(x) = 1/x → domain = ℝ \ {0} |
| **Image (Range)** | All possible output values f(x) | f(x) = x² → image = [0, ∞) |
| **Invertible** | One-to-one: each output comes from exactly one input (passes **horizontal line test**) | f(x) = 2x+1 ✓; f(x) = x² ✗ |

A function is **not invertible** if two different inputs give the same output (a horizontal line hits the graph more than once).

---

### Exercise 1 — Worked Solutions

**(i) f(x) = 2x + 1** — linear function

- Domain: ℝ (all real numbers)
- Image: ℝ (line goes from −∞ to +∞)
- Invertible: **Yes** — strictly increasing, every horizontal line hits exactly once
- Inverse: y = 2x+1 → x = (y−1)/2 → f⁻¹(x) = (x−1)/2

---

**(ii) Piecewise function:**
```
f(x) = x²       for 0 ≤ x ≤ 2
       3 − x    for 2 < x < 3
       3         for x = 3
```

- Domain: [0, 3]
- At x=2: from left x² = 4; from right 3−x = 1 → **discontinuity at x=2**
- At x=3: 3−x approaches 0 from the left, but f(3) = 3 → **discontinuity at x=3**
- Image: f maps to [0, 4] from the x² piece, (0, 1) from 3−x piece, and {3} from x=3
  - x² for [0,2]: values [0, 4]
  - 3−x for (2,3): values (0, 1)
  - Combined image: [0, 4]
- Invertible: **No** — x² is not 1-to-1 over [0,2]? Actually on [0,2] x² IS increasing so it is 1-to-1 there. But the separate pieces can produce overlapping values. For instance f(1) = 1 (from x² piece) and f(2.something) also = 1 (from 3−x piece when x=2). Check: 3−x = 1 → x=2, but x=2 is in the x² piece (f(2)=4). So actually no overlap. However the piecewise function is **not invertible** as a whole because of the jump discontinuities — the mapping is not clean enough for a standard inverse.

---

**(iii) f(x) = e^(−x+1) + 2** — exponential with shift

- Domain: ℝ
- Image: Since e^(anything) > 0, we have e^(−x+1) > 0, so f(x) > 2 → Image: **(2, ∞)**
- Invertible: **Yes** — strictly decreasing (as x increases, −x+1 decreases, so e^(−x+1) decreases), passes horizontal line test
- Inverse: y = e^(−x+1) + 2 → y−2 = e^(−x+1) → ln(y−2) = −x+1 → x = 1 − ln(y−2)

---

**(iv) f(x) = 1/(x² + 1)** — rational function

- Domain: ℝ (denominator x²+1 ≥ 1 > 0, never zero)
- x² + 1 ≥ 1, so f(x) = 1/(x²+1) ≤ 1. At x=0: f(0) = 1. As x→±∞: f(x)→0.
- Image: **(0, 1]**
- Invertible: **No** — symmetric around x=0 (even function): f(1) = f(−1) = 1/2. Horizontal line at y=0.5 hits twice.

---

## Part 2: Differentiation Rules

### The core rules

| Rule | Formula | When to use |
|------|---------|------------|
| **Constant** | d/dx(c) = 0 | any constant term |
| **Power** | d/dx(xⁿ) = nxⁿ⁻¹ | xⁿ, √x = x^(1/2), 1/x = x⁻¹ |
| **Constant multiple** | d/dx(c·f) = c·f′ | coefficient in front |
| **Sum / difference** | (f ± g)′ = f′ ± g′ | adding/subtracting functions |
| **Product** | (f·g)′ = f′g + fg′ | two functions multiplied |
| **Quotient** | (f/g)′ = (f′g − fg′) / g² | fraction |
| **Chain** | (f(g(x)))′ = f′(g(x))·g′(x) | function inside function |

### Special derivatives to memorise

| f(x) | f′(x) | Note |
|------|--------|------|
| eˣ | eˣ | Derivative of eˣ is itself |
| e^(g(x)) | e^(g(x)) · g′(x) | Chain rule — multiply by inner derivative |
| ln(x) | 1/x | Only for x > 0 |
| ln(g(x)) | g′(x) / g(x) | Chain rule version |
| sin(x) | cos(x) | |
| cos(x) | −sin(x) | Note the minus sign |

---

### Exercise 2 — All 13 Derivatives

**(a) f(x) = 10x⁸ − 5x⁷ + 2**

Power rule term by term:  
f′(x) = **80x⁷ − 35x⁶**

---

**(b) f(x) = 3x³ − 3√x = 3x³ − 3x^(1/2)**

Power rule: d/dx(x^(1/2)) = (1/2)x^(−1/2) = 1/(2√x)  
f′(x) = 9x² − 3·(1/2)x^(−1/2) = **9x² − 3/(2√x)**

---

**(c) f(x) = x²√x = x²·x^(1/2) = x^(5/2)**

Combine first: x^(5/2)  
f′(x) = (5/2)x^(3/2) = **(5/2)x^(3/2)**  
Or equivalently: (5/2)√(x³) = (5/2)x√x

---

**(d) f(x) = x⁴eˣ — PRODUCT RULE**

u = x⁴ → u′ = 4x³  
v = eˣ → v′ = eˣ  
f′(x) = u′v + uv′ = 4x³·eˣ + x⁴·eˣ = **eˣ(4x³ + x⁴) = x³eˣ(x + 4)**

---

**(e) f(x) = x⁻⁴eˣ — PRODUCT RULE**

u = x⁻⁴ → u′ = −4x⁻⁵  
v = eˣ → v′ = eˣ  
f′(x) = −4x⁻⁵·eˣ + x⁻⁴·eˣ = eˣ·x⁻⁵(−4 + x) = **eˣ(x − 4) / x⁵**

---

**(f) f(x) = (x−1)/(x+1) — QUOTIENT RULE**

u = x−1 → u′ = 1  
v = x+1 → v′ = 1  
f′(x) = (u′v − uv′) / v² = [(1)(x+1) − (x−1)(1)] / (x+1)²  
= [x+1 − x+1] / (x+1)² = **2/(x+1)²**

---

**(g) f(x) = (3x²+4)/(2x) — QUOTIENT RULE (or simplify first)**

Simplify: f(x) = 3x²/(2x) + 4/(2x) = (3/2)x + 2x⁻¹  
f′(x) = 3/2 + 2·(−1)x⁻² = **3/2 − 2/x²**

Also written as (3x² − 4)/(2x²) ← same thing, multiply through.

---

**(h) f(x) = sin(x) − cos(x)**

f′(x) = cos(x) − (−sin(x)) = **cos(x) + sin(x)**

---

**(i) f(x) = √(2x+1) = (2x+1)^(1/2) — CHAIN RULE**

Outer: (u)^(1/2) → (1/2)u^(−1/2)  
Inner: u = 2x+1 → u′ = 2  
f′(x) = (1/2)(2x+1)^(−1/2)·2 = **1/√(2x+1)**

---

**(j) f(x) = e^(sin(x)) — CHAIN RULE**

Outer: e^u → e^u  
Inner: u = sin(x) → u′ = cos(x)  
f′(x) = **e^(sin(x)) · cos(x)**

---

**(k) f(x) = e^(3x⁵+x) — CHAIN RULE**

Outer: e^u → e^u  
Inner: u = 3x⁵+x → u′ = 15x⁴+1  
f′(x) = **e^(3x⁵+x) · (15x⁴ + 1)**

---

**(l) f(x) = ln(x⁴ − x) — CHAIN RULE**

Outer: ln(u) → 1/u  
Inner: u = x⁴−x → u′ = 4x³−1  
f′(x) = **(4x³ − 1) / (x⁴ − x)**

---

**(m) f(x) = x^(sin(2x)) — EXPONENTIAL TRICK**

The exponent depends on x, so power rule doesn't apply.  

**Step 1 — Rewrite using e^(ln):**  
x^(sin(2x)) = e^(sin(2x)·ln(x))

**Step 2 — Let g(x) = sin(2x)·ln(x) and apply chain rule + product rule:**

g(x) = sin(2x)·ln(x) — product of two functions  
g′(x) = cos(2x)·2·ln(x) + sin(2x)·(1/x)  
g′(x) = 2cos(2x)ln(x) + sin(2x)/x

**Step 3 — Apply d/dx(e^(g(x))) = e^(g(x))·g′(x):**

f′(x) = e^(sin(2x)·ln(x)) · [2cos(2x)ln(x) + sin(2x)/x]  
f′(x) = **x^(sin(2x)) · [2cos(2x)·ln(x) + sin(2x)/x]**

---

## Part 3: Higher-Order Derivatives

Just differentiate again (and again).

**Notation:**  
f′(x) = first derivative  
f′′(x) = second derivative (derivative of f′)  
f′′′(x) = third derivative

### Exercise 3 — Worked Solutions

**(a) f(x) = x⁴ + 2x**

f′(x) = 4x³ + 2  
f′′(x) = 12x²  
f′′′(x) = **24x**

---

**(b) f(x) = e^(2x)**

f′(x) = 2e^(2x)  
f′′(x) = 4e^(2x)  
f′′′(x) = **8e^(2x)**

Pattern: each time, multiply by another factor of 2 → f^(n)(x) = 2ⁿe^(2x)

---

**(c) f(x) = sin(x)**

f′(x) = cos(x)  
f′′(x) = −sin(x)  
f′′′(x) = **−cos(x)**

The cycle repeats every 4 steps: sin → cos → −sin → −cos → sin → …

---

**(d) f(x) = 5x⁵ + 3cos(x) − eˣ**

f′(x) = 25x⁴ − 3sin(x) − eˣ  
f′′(x) = 100x³ − 3cos(x) − eˣ  
f′′′(x) = **300x² + 3sin(x) − eˣ**

---

## Part 4: Derivatives with Respect to a Specific Variable

When a function has multiple letters, the question specifies which is the variable. All other letters are treated as **constants** (like numbers).

### Exercise 4 — Worked Solutions

**(a) f(b) = 1 − e^(−ab)** — differentiate with respect to b (a is constant)

Outer: 1 − e^u → −e^u  
Inner: u = −ab → du/db = −a  
f′(b) = −e^(−ab) · (−a) = **a·e^(−ab)**

---

**(b) f(c) = e^(2ac+b)** — differentiate with respect to c (a, b are constants)

Inner: u = 2ac+b → du/dc = 2a  
f′(c) = **2a·e^(2ac+b)**

---

**(c) f(y) = 1 − e^(−αy^β)** — differentiate with respect to y (α, β are constants)

Inner: u = −αy^β → du/dy = −α·βy^(β−1)  
f′(y) = −e^(−αy^β) · (−αβy^(β−1)) = **αβy^(β−1) · e^(−αy^β)**

---

**(d) f(θ) = μ − 1/(ν+θ) = μ − (ν+θ)⁻¹** — differentiate with respect to θ (μ, ν constants)

Outer: (ν+θ)⁻¹ → −(ν+θ)⁻²  
Inner: d/dθ(ν+θ) = 1  
f′(θ) = 0 − (−1)(ν+θ)⁻² · 1 = **1/(ν+θ)²**

---

## Part 5: Optimization — Local Minima and Maxima

### Method

1. Find f′(x) = 0 → these are **critical points**
2. Apply **second derivative test** at each critical point:
   - f′′(x) > 0 → local **minimum** (curve is concave up, like a bowl)
   - f′′(x) < 0 → local **maximum** (curve is concave down, like a hill)
   - f′′(x) = 0 → inconclusive

### Exercise 5 — f(x) = x³ − 3x − 1

**Step 1 — First derivative and critical points:**

f′(x) = 3x² − 3 = 3(x² − 1) = 3(x−1)(x+1)

f′(x) = 0 → **x = −1** and **x = 1**

---

**Step 2 — Second derivative:**

f′′(x) = 6x

---

**Step 3 — Classify:**

| x | f′(x) | f′′(x) | f(x) | Type |
|---|-------|--------|------|------|
| −1 | 0 | 6·(−1) = **−6 < 0** | (−1)³−3(−1)−1 = −1+3−1 = **1** | **Local maximum** |
| 1 | 0 | 6·(1) = **+6 > 0** | (1)³−3(1)−1 = 1−3−1 = **−3** | **Local minimum** |

**Local maximum at (−1, 1)**  
**Local minimum at (1, −3)**

```r
# Draw the curve in R
curve(x^3 - 3*x - 1, from=-3, to=3, col="darkblue", lwd=2,
      main="f(x) = x³ - 3x - 1")
abline(h=0, col="gray")
points(c(-1, 1), c(1, -3), col=c("red", "blue"), pch=19, cex=1.5)
```

---

## Part 6: pdf = F′(x) — Connecting Calculus to Continuous Distributions

**Key rule for continuous random variables:**

> **f(x) = F′(x)**
>
> The probability density function (pdf) is the first derivative of the cumulative distribution function (CDF).

This is the continuous version of "pdf adds up to 1" — instead of summing, we integrate. And the derivative undoes the integral.

### Exercise 6a — Uniform Distribution

**Given CDF:**
```
F(x) = 0           for x < a
       (x−a)/(b−a)  for a ≤ x ≤ b
       1            for b < x
```

**Differentiate in each region:**

For x < a: F′(x) = 0 → f(x) = 0  
For a ≤ x ≤ b: F′(x) = d/dx[(x−a)/(b−a)] = **1/(b−a)**  
For b < x: F′(x) = 0 → f(x) = 0

**Result: f(x) = 1/(b−a) for a ≤ x ≤ b** — exactly the Uniform pdf we know. ✓

---

### Exercise 6b — Exponential Distribution

**Given CDF:**
```
F(x) = 1 − e^(−λx)   for x ≥ 0
       0               otherwise
```

**Differentiate for x ≥ 0:**

F′(x) = d/dx[1 − e^(−λx)]  
= 0 − e^(−λx)·(−λ)  
= **λe^(−λx)**

**Result: f(x) = λe^(−λx) for x ≥ 0** — this is the **Exponential distribution** pdf.

**X ~ Exp(λ):**

| Formula | Value |
|---------|-------|
| pdf | f(x) = λe^(−λx), x ≥ 0 |
| CDF | F(x) = 1 − e^(−λx) |
| E(X) | 1/λ |
| Var(X) | 1/λ² |

**What it models:** Time between events (waiting time) — the continuous counterpart to Geometric distribution.

**Fraud example:** If fraud alerts arrive at rate λ = 3/hour, the time X between consecutive alerts follows X ~ Exp(3). E(X) = 1/3 hour = 20 minutes between alerts. P(wait < 10 min) = P(X < 1/6) = 1 − e^(−3·1/6) = 1 − e^(−0.5) ≈ 0.39.

```r
# Exponential distribution in R: dexp, pexp, qexp, rexp
dexp(1, rate=3)          # pdf at x=1 for Exp(3)
pexp(1/6, rate=3)        # P(X < 10 min) where X in hours
curve(dexp(x, rate=3), from=0, to=3, col="darkred", lwd=2,
      main="Exp(3): time between fraud alerts")
```

---

## Differentiation Rules — Quick Reference Card

| Function | Derivative |
|---------|-----------|
| c | 0 |
| xⁿ | nxⁿ⁻¹ |
| eˣ | eˣ |
| e^(g(x)) | e^(g(x))·g′(x) |
| ln(x) | 1/x |
| ln(g(x)) | g′(x)/g(x) |
| sin(x) | cos(x) |
| cos(x) | −sin(x) |
| f·g | f′g + fg′ |
| f/g | (f′g − fg′)/g² |
| f(g(x)) | f′(g(x))·g′(x) |

---

## Updated Distribution Table (All Distributions)

| Distribution | Type | Key formula | E(X) | Var(X) |
|---|---|---|---|---|
| Bernoulli B(1,p) | Discrete | f(k)=p^k(1-p)^(1-k) | p | p(1-p) |
| Binomial B(n,p) | Discrete | C(n,k)p^k(1-p)^(n-k) | np | np(1-p) |
| Geometric Geo(p) | Discrete | p(1-p)^(k-1) | 1/p | (1-p)/p² |
| Poisson Poi(λ) | Discrete | e^(-λ)λ^k/k! | λ | λ |
| Hypergeometric H(N,M,n) | Discrete | C(M,k)C(N-M,n-k)/C(N,n) | nM/N | — |
| Uniform U[a,b] | Continuous | 1/(b-a) | (a+b)/2 | (b-a)²/12 |
| **Exponential Exp(λ)** | **Continuous** | **λe^(−λx)** | **1/λ** | **1/λ²** |
