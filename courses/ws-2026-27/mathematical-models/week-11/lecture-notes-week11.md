# Mathematical Models — Week 11 Lecture Notes
**Course:** Mathematical Models  
**Instructor:** Prof. Dr. Marlene Müller  
**Date:** Tuesday, December 15, 2026 (last lecture before Christmas break)  
**Topics:** Antiderivatives · Definite Integrals · Integration and Continuous Distributions (pdf, E(X), CDF)

---

## Why Integration Matters for Distributions

For **continuous** random variables, every probability calculation is an integral:

| What you want | Formula |
|---|---|
| P(a ≤ X ≤ b) | ∫ₐ^b f(x) dx |
| E(X) | ∫₋∞^∞ x·f(x) dx |
| CDF: P(X ≤ x) | F(x) = ∫₋∞^x f(t) dt |
| Valid pdf check | ∫₋∞^∞ f(x) dx = 1 (and f(x) ≥ 0) |

We already used these for Uniform (rectangle areas) but now need proper integration tools.

---

## Part 1: Antiderivatives (Indefinite Integrals)

### What is an antiderivative?

F(x) is an antiderivative of f(x) if **F′(x) = f(x)**. In other words: "which function, when differentiated, gives me f(x)?"

The indefinite integral ∫f(x)dx = F(x) + C, where C is any constant (since constants vanish when differentiated).

### Key antiderivative rules

| f(x) | ∫f(x)dx | Rule |
|------|---------|------|
| xⁿ (n ≠ −1) | xⁿ⁺¹/(n+1) + C | Power rule — add 1 to exponent, divide by new exponent |
| 1/x = x⁻¹ | ln\|x\| + C | Special case of power rule |
| eˣ | eˣ + C | eˣ is its own antiderivative |
| e^(ax) | (1/a)·e^(ax) + C | Chain rule in reverse — divide by inner constant |
| c·f(x) | c·∫f(x)dx | Constant passes through the integral |
| f(x) ± g(x) | ∫f dx ± ∫g dx | Sum/difference rule |

**Power rule memory aid:** "raise power by 1, divide by new power"  
d/dx(xⁿ) = nxⁿ⁻¹ → reverse: ∫xⁿ dx = xⁿ⁺¹/(n+1)

---

### Exercise 1 — All 5 Antiderivatives

**(a) f(x) = 4x³ + 3x + 1**

Term by term:
- ∫4x³ dx = 4·x⁴/4 = x⁴
- ∫3x dx = 3·x²/2
- ∫1 dx = x

**F(x) = x⁴ + (3/2)x² + x + C**

Verify: F′(x) = 4x³ + 3x + 1 ✓

---

**(b) f(x) = (x − 2)²**

Expand first: (x−2)² = x² − 4x + 4

∫(x² − 4x + 4) dx = x³/3 − 2x² + 4x + C

**F(x) = x³/3 − 2x² + 4x + C**

Verify: F′(x) = x² − 4x + 4 = (x−2)² ✓

---

**(c) f(x) = √(x³) = x^(3/2)**

Apply power rule: n = 3/2 → new exponent = 3/2 + 1 = 5/2; divide by 5/2 = multiply by 2/5

**F(x) = (2/5)x^(5/2) + C**

Verify: F′(x) = (2/5)·(5/2)x^(3/2) = x^(3/2) = √(x³) ✓

---

**(d) f(x) = 3eˣ**

∫3eˣ dx = 3eˣ + C (eˣ is its own antiderivative)

**F(x) = 3eˣ + C**

---

**(e) f(x) = 3e^(3x)** — chain rule in reverse

∫e^(3x) dx = (1/3)e^(3x) [divide by inner derivative = 3]  
So ∫3e^(3x) dx = 3·(1/3)e^(3x) = e^(3x)

**F(x) = e^(3x) + C**

Verify: F′(x) = e^(3x)·3 = 3e^(3x) ✓

---

## Part 2: Definite Integrals

### Fundamental Theorem of Calculus

∫ₐ^b f(x)dx = F(b) − F(a)

where F is any antiderivative of f. The constant C always cancels out.

**Steps:**
1. Find antiderivative F(x)
2. Calculate F(b) − F(a) (write [F(x)]ₐ^b)

---

### Exercise 2 — Three Definite Integrals

**(a) ∫₀² (3x+1)² dx**

**Step 1 — Expand:** (3x+1)² = 9x² + 6x + 1

**Step 2 — Antiderivative:** ∫(9x² + 6x + 1) dx = 3x³ + 3x² + x

**Step 3 — Evaluate:**  
[3x³ + 3x² + x]₀² = (3·8 + 3·4 + 2) − (0)  
= 24 + 12 + 2 = **38**

---

**(b) ∫₋₁¹ x³ dx**

Antiderivative: x⁴/4

[x⁴/4]₋₁¹ = (1⁴/4) − ((−1)⁴/4) = 1/4 − 1/4 = **0**

**Why zero?** x³ is an **odd function** — symmetric around the origin, so the negative area (x<0) exactly cancels the positive area (x>0). Any odd function integrated symmetrically around 0 gives 0.

---

**(c) ∫₁² (1/x) dx**

Antiderivative of 1/x is ln(x).

[ln(x)]₁² = ln(2) − ln(1) = ln(2) − 0 = **ln(2) ≈ 0.6931**

---

## Part 3: Integration and the Valid pdf Condition

### The rule

For f(x) to be a valid **pdf of a continuous distribution**:

1. **f(x) ≥ 0** everywhere
2. **∫₋∞^∞ f(x) dx = 1** — total probability = 1

We use this to solve for unknown constants.

### The E(X) formula for continuous RVs

**E(X) = ∫₋∞^∞ x · f(x) dx**

Same idea as the discrete version Σx·f(x), but integration instead of summation.

---

### Exercise 3 — f(x) = ax on [0,2]

f(x) = ax for 0 ≤ x ≤ 2, 0 otherwise

**(a) Find a:**

∫₋∞^∞ f(x) dx = ∫₀² ax dx = a · [x²/2]₀² = a · 2 = 2a = 1

**a = 1/2**

So f(x) = x/2 for 0 ≤ x ≤ 2 (a triangle-shaped pdf — rises linearly from 0 at x=0 to 1 at x=2).

---

**(b) E(X):**

E(X) = ∫₀² x · f(x) dx = ∫₀² x · (x/2) dx = ∫₀² x²/2 dx

= [x³/6]₀² = 8/6 = **4/3 ≈ 1.333**

The distribution is concentrated toward the right end of [0,2] (makes sense — the pdf is bigger for larger x), so E(X) = 4/3 > 1 (right of center).

---

**(c) P(X ≤ 1):**

P(X ≤ 1) = ∫₀¹ (x/2) dx = [x²/4]₀¹ = 1/4 = **0.25**

Only 25% of the probability mass is in the lower half [0,1], because the pdf is small there (triangle starts thin at x=0).

---

## Part 4: CDF from pdf by Integration

### The rule

F(x) = P(X ≤ x) = ∫₋∞^x f(t) dt

For a piecewise pdf, integrate from the left boundary of the support up to x.

**Important:** F must be:
- 0 before the support starts
- An increasing function inside the support
- 1 after the support ends

### Exercise 4 — f(x) = (x−1)/2 on [1,3]

f(x) = (x−1)/2 for 1 ≤ x ≤ 3, 0 otherwise

**Verify it's a valid pdf first:**  
∫₁³ (x−1)/2 dx = [(x−1)²/4]₁³ = (3−1)²/4 − 0 = 4/4 = 1 ✓

**CDF in each region:**

**For x < 1:** F(x) = 0

**For 1 ≤ x ≤ 3:**
F(x) = ∫₁^x (t−1)/2 dt

Apply power rule: ∫(t−1)/2 dt = (t−1)²/4

F(x) = [(t−1)²/4]₁^x = (x−1)²/4 − 0 = **(x−1)²/4**

**For x > 3:** F(x) = 1

**Check:**
- F(1) = (1−1)²/4 = 0 ✓
- F(3) = (3−1)²/4 = 4/4 = 1 ✓
- F′(x) = 2(x−1)/4 = (x−1)/2 = f(x) ✓ (matches the pdf)

---

## Part 5: Solving for the Upper Boundary of Support

### Exercise 5 — f(x) = 3x² on [0,c]

f(x) = 3x² for 0 ≤ x ≤ c, 0 otherwise

**(a) Find c:**

∫₀^c 3x² dx = [x³]₀^c = c³ = 1

**c³ = 1 → c = 1**

So f(x) = 3x² for 0 ≤ x ≤ 1.

---

**(b) Graph and image of f(x):**

f is a parabola on [0,1]:
- f(0) = 3·0² = 0 (starts at zero)
- f(1) = 3·1² = 3 (ends at 3)
- f is strictly increasing on [0,1]

**Image (range) of f:** [0, 3]

```r
# Draw the pdf in R
curve(3*x^2, from=0, to=1, col="darkred", lwd=2,
      xlim=c(-0.2, 1.2), ylim=c(-0.1, 3.2),
      main="pdf: f(x) = 3x² for x in [0,1]",
      xlab="x", ylab="f(x)")
abline(h=0, col="gray")
# Mark the range
abline(h=3, lty=2, col="steelblue")
text(0.5, 3.1, "max = 3", col="steelblue")
```

**Note:** The area under a valid pdf is always 1 — but the pdf values themselves can exceed 1! Here f(1)=3. Only the integral (area) needs to be 1, not the height.

---

## Summary: Integration Rules Reference Card

| ∫ ... dx | Result | Note |
|---------|--------|------|
| xⁿ | xⁿ⁺¹/(n+1) + C | n ≠ −1 |
| x^(1/2) = √x | (2/3)x^(3/2) + C | |
| x^(3/2) = √(x³) | (2/5)x^(5/2) + C | |
| 1/x | ln\|x\| + C | |
| eˣ | eˣ + C | |
| e^(ax) | (1/a)e^(ax) + C | divide by inner constant |
| c·f(x) | c·F(x) + C | constant passes through |

---

## Summary: Connecting Integration to Distributions

| Task | Method |
|------|--------|
| Find constant (a or c) for valid pdf | Set ∫f(x)dx = 1, solve |
| Compute E(X) | ∫x·f(x) dx over support |
| Compute P(a ≤ X ≤ b) | ∫ₐ^b f(x) dx |
| Derive CDF from pdf | F(x) = ∫_{left boundary}^x f(t) dt |
| Verify CDF | F′(x) = f(x), F(left)=0, F(right)=1 |

---

## Exam Note

This week is the last lecture before the Christmas break. Key topics for the exam:
- All antiderivative rules (especially power rule and e^(ax))
- Setting up definite integrals and evaluating them
- Using ∫f=1 to find unknown constants
- Computing E(X) with integration
- Deriving the CDF by integrating the pdf
- pdf ≥ 0 and total area = 1 are the two conditions for a valid pdf
