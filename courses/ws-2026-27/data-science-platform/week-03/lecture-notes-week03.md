# Data Science Platform — Week 3
**From Mean to Correlation**
Prof. Dr. Peter Erdelt | BHT Berlin | Oct 19, 2026 (Monday)
Slides 75–80

---

## Key Concepts This Week

- **Expectation E(X)** — the "balance point" of a distribution; arithmetic mean of data
- **Variance** — average squared deviation from the mean; population (÷n) vs sample (÷n−1)
- **Standard deviation σ** — square root of variance; brings units back; basis for z-scores and anomaly scoring
- **Covariance** — average signed rectangle area; measures direction of co-movement (sign only is meaningful)
- **Pearson's r** — normalised covariance; unitless; always in [−1, 1]; three equivalent formulations
- **Regression** — slope and intercept derived from r, r² = fraction of variance explained
- **Pitfalls** — r only catches linear patterns; outliers, Anscombe's quartet, Simpson's paradox

**Running example throughout:** 5 students — Anna (2h, 50pts), Ben (4h, 80pts), Clara (6h, 60pts), David (8h, 70pts), Emma (10h, 90pts)

---

## 1. Expectation E(X)

### What it is

E(X) is the **long-run average** — the balance point of a probability distribution.

For a discrete random variable:
```
E(X) = Σ x · P(X = x)
```

For a data sample with n equally-likely outcomes (i.e. x̄):
```
E(X) = (1/n) Σ xᵢ
```

**Intuition:** Place weights proportional to their probabilities on a seesaw. The seesaw balances at E(X).

### Rules

| Rule | Formula | Note |
|------|---------|------|
| Linear shift | E(aX + b) = a·E(X) + b | multiply shifts the mean, adding shifts it |
| Additivity | E(X + Y) = E(X) + E(Y) | always holds — no independence required |

### Fraud example

If reviewing a fraud alert: probability 0.3 it's a £50 loss, 0.1 it's a £200 loss, 0.6 it's nothing:
```
E(loss) = 50 × 0.3 + 200 × 0.1 + 0 × 0.6 = 15 + 20 = £35 per alert
```
Expected value drives the "expected annual loss" metric in risk scoring.

### Running example

x̄ (hours) = (2+4+6+8+10)/5 = **6h**
ȳ (points) = (50+80+60+70+90)/5 = **70pts**

---

## 2. Variance

### What it is

Variance measures **spread** around the mean — average squared distance from x̄.

```
Population variance:  σ² = Var(X) = (1/n)   Σ (xᵢ − x̄)²
Sample variance:      s²           = (1/n−1) Σ (xᵢ − x̄)²   ← Bessel's correction
```

**Shortcut:** Var(X) = E(X²) − (E(X))²

### Why ÷n vs ÷n−1?

When you estimate variance from a sample, dividing by n **underestimates** the true variance — the sample tends to cluster closer to its own mean than the population does. Dividing by n−1 corrects for this bias (Bessel's correction).

Rule of thumb: if your dataset **is** the full population → ÷n. If it's a **sample** from a larger population → ÷n−1.

### Python: who uses which?

```python
import numpy as np
import pandas as pd

x = [2, 4, 6, 8, 10]

np.var(x)           # 8.0  — population (÷n)  ← numpy default
np.var(x, ddof=1)   # 10.0 — sample (÷n-1)
pd.Series(x).var()  # 10.0 — pandas default is SAMPLE (÷n-1)

# Covariance matrix (sample, ÷n-1 — matches RapidMiner's output)
df = pd.DataFrame({'hours': x, 'points': [50,80,60,70,90]})
df.cov()
# diagonal = sample variances, off-diagonal = sample covariances
```

### Running example

Deviations for X (hours): −4, −2, 0, +2, +4 → squares: 16, 4, 0, 4, 16 → sum = 40
**σ_X² = 40/5 = 8** (population)

Deviations for Y (points): −20, +10, −10, 0, +20 → squares: 400, 100, 100, 0, 400 → sum = 1000
**σ_Y² = 1000/5 = 200** (population)

---

## 3. Standard Deviation & Z-scores

### Standard deviation σ

σ = √Var(X) — same units as the original data.

Running example:
- σ_X = √8 ≈ **2.83 hours**
- σ_Y = √200 ≈ **14.14 points**

### Z-score: standardising

The z-score tells you how many standard deviations a value is from the mean:
```
z = (x − x̄) / σ
```

After z-scoring: mean = 0, standard deviation = 1 — regardless of original units. This makes different variables comparable on the same scale.

**Fraud example at eBay:** You have two seller signals — underpricing ratio (e.g. 0.70) and account age (e.g. 45 days). Their raw scales are meaningless to compare. After z-scoring, a z = 2.5 means "2.5 standard deviations above the average seller" — now you can combine them linearly in a risk score.

### Chebyshev's inequality

For **any** distribution (not assuming normality):
```
P(|X − μ| ≥ kσ) ≤ 1/k²
```

- k=2: at most 25% of values can be more than 2σ from the mean (≥75% within 2σ)
- k=3: at most 11% can be more than 3σ from the mean

For a normal distribution these bounds are much tighter (2σ → 95.4%, 3σ → 99.7%), but Chebyshev works even when you don't know the distribution shape.

---

## 4. Covariance

### What it is

Covariance measures whether two variables **tend to deviate in the same direction**:
```
cov(X, Y) = (1/n) Σ (xᵢ − x̄)(yᵢ − ȳ)
```
Shortcut: cov(X, Y) = E(XY) − E(X)·E(Y)

### Rectangle intuition

Draw horizontal and vertical lines at (x̄, ȳ) — this divides the scatter plot into 4 quadrants. For each point:
- **Top-right** (above x̄, above ȳ): both deviations positive → product **positive**
- **Bottom-left** (below x̄, below ȳ): both negative → product **positive**
- **Top-left** or **Bottom-right**: mixed signs → product **negative**

Covariance = average signed area. Mostly blue (positive) → cov > 0. Mostly red → cov < 0.

### The units problem

cov(hours, points) has units of **h·pts**. Switch hours to minutes and covariance scales by 60 — the number changes but the sign stays. This is why covariance is useful for direction, but not for comparing magnitudes across different pairs of variables.

### Special cases

```
cov(X, X) = Var(X)
Var(X + Y) = Var(X) + Var(Y) + 2·cov(X, Y)
```

If X and Y are independent: cov(X, Y) = 0 and Var(X + Y) = Var(X) + Var(Y).

**Portfolio example:** Two stocks each with 20% volatility (σ=20%). σ_portfolio = √(200 + 200ρ) where ρ is their correlation. If ρ=0: σ = √200 ≈ 14.1% (diversification benefit). If ρ=1: σ = 20% (no benefit).

### Running example

| Student | x−x̄ | y−ȳ | product |
|---------|------|------|---------|
| Anna    | −4   | −20  | +80     |
| Ben     | −2   | +10  | −20     |
| Clara   | 0    | −10  | 0       |
| David   | +2   | 0    | 0       |
| Emma    | +4   | +20  | +80     |

Sum = 140; **cov = 140/5 = 28 h·pts** (population)
Sample: 140/4 = **35 h·pts** (Bessel-corrected)

---

## 5. Pearson's r — Correlation Coefficient

### What it is

r solves the units problem of covariance by normalising:
```
r = cov(X, Y) / (σ_X · σ_Y)
```

Always in **[−1, 1]** (guaranteed by the Cauchy–Schwarz inequality).

### Three equivalent formulations

**Formulation 1 — Normalised covariance** (most common):
```
r = cov(X, Y) / (σ_X · σ_Y)
```

**Formulation 2 — Mean product of z-scores** (what r actually computes):
```
r = (1/n) Σ z_xᵢ · z_yᵢ
```
Both high (both above average) → positive contribution. Mix of high/low → negative contribution.

**Formulation 3 — Cosine of angle between deviation vectors** (geometric):
```
r = cos(θ)
where ū = (x₁−x̄, x₂−x̄, …, xₙ−x̄)
      v̄ = (y₁−ȳ, y₂−ȳ, …, yₙ−ȳ)
```
r = 1 → same direction (θ=0°), r = 0 → perpendicular (θ=90°), r = −1 → opposite (θ=180°)

For the running example: ū = (−4, −2, 0, 2, 4), v̄ = (−20, 10, −10, 0, 20) → θ ≈ 45.6°, cos(45.6°) ≈ 0.700 ✓

### Running example

```
r = cov / (σ_X · σ_Y) = 28 / (√8 × √200) = 28 / (2.83 × 14.14) = 28 / 40 = 0.700
```

Note: the (1/n) in cov cancels with the (1/n) in σ_X and σ_Y, so population and sample formulas give identical r.

### Interpreting r (Cohen 1988)

| |r| | Strength |
|-----|----------|
| < 0.1 | Negligible |
| 0.1–0.3 | Weak |
| 0.3–0.5 | Moderate |
| > 0.5 | Strong |

### r² — variance explained

r² = 0.49 → the regression line explains **49% of the variance in Y**.
The remaining 51% is unexplained by the linear relationship with X.

### Regression line from r

```
slope b     = cov / σ_X²   = 28 / 8      = 3.5 pts/h
intercept a = ȳ − b·x̄     = 70 − 3.5×6 = 49

ŷ = 49 + 3.5x
```

For each additional hour studied, a student is predicted to score 3.5 more points.

### Properties of r

- r is **invariant** under positive linear scaling: r(aX+b, cY+d) = r(X,Y) if a,c > 0
- Negating one variable flips the sign: r(−X, Y) = −r(X, Y)
- r only measures **linear** association — it misses any non-linear relationship

---

## 6. Pitfalls — When r Misleads

### Pitfall 1: Curved relationships

r ≈ 0 for y = x² centred at x = 0 — despite a perfect functional relationship. Pearson r measures **linear** correlation only.

**Fix:** Use Spearman's ρ (ranks) for monotone but non-linear relationships.

**Fraud example:** Fraud rate vs account age may be U-shaped — brand-new accounts are risky, established accounts are safe, but very-old accounts with a sudden spike in activity are risky again. Pearson r ≈ 0 would miss the pattern entirely.

### Pitfall 2: Outliers

One outlier in 31 otherwise uncorrelated points can manufacture |r| > 0.5 — or destroy a strong correlation. Always check scatter plots.

### Pitfall 3: Anscombe's Quartet (1973)

Four datasets with **identical** summary statistics:
- x̄ = 9.0, ȳ = 7.5
- σ_X = 3.32, σ_Y = 2.03
- r = 0.816
- Regression line: ŷ = 3 + 0.5x

But completely different scatter plots:
1. **Dataset I:** Clean linear scatter — r = 0.816 is a valid description
2. **Dataset II:** Perfect parabola — r here is meaningless (should fit a curve)
3. **Dataset III:** Near-perfect line, but one outlier drives r up
4. **Dataset IV:** Vertical cluster of identical x-values + one outlier — all of r comes from that one point

**Key lesson: Always visualise your data. Summary statistics lie alone.**

### Pitfall 4: Simpson's Paradox

Aggregated correlations can **reverse sign** when you account for a grouping variable.

**Iris dataset example (slides 75–77):**
- Pooled (all 150 flowers, ignoring species): r(sepal_length, sepal_width) ≈ **−0.118**
- Per species: setosa **+0.74**, versicolor **+0.53**, virginica **+0.46**

All three species show positive correlation within themselves, but the pooled result is negative. Why? Setosa has small sepals in both dimensions; virginica has large ones. When species are mixed, the between-species size differences dominate and flip the sign.

**Fraud example:** Overall, item price and fraud probability might show negative correlation (cheap items get more fraud reports). But within each product category, the relationship reverses — within electronics, expensive items are more targeted. Pooled statistics mislead; always stratify by relevant subgroups.

**Rule: whenever you see a correlation, ask "does it hold within subgroups?"**

---

## 7. Python Code

```python
import numpy as np
import pandas as pd
from sklearn.datasets import load_iris

# ── Variance ──────────────────────────────────────────────────
x = [2, 4, 6, 8, 10]
y = [50, 80, 60, 70, 90]

np.var(x)            # 8.0  — population ÷n
np.var(x, ddof=1)    # 10.0 — sample ÷n-1
pd.Series(x).var()   # 10.0 — pandas default = sample

# ── Covariance matrix ─────────────────────────────────────────
df = pd.DataFrame({'hours': x, 'points': y})
df.cov()
#         hours  points
# hours    10.0    35.0   ← sample variances/covariances (÷n-1)
# points   35.0   250.0

# ── Correlation ───────────────────────────────────────────────
df.corr()            # [[1.0, 0.7], [0.7, 1.0]]
np.corrcoef(x, y)    # same

# ── Z-score version of r ──────────────────────────────────────
zx = (np.array(x) - np.mean(x)) / np.std(x)
zy = (np.array(y) - np.mean(y)) / np.std(y)
np.mean(zx * zy)     # 0.700

# ── Simpson's Paradox (Iris) ──────────────────────────────────
iris = load_iris(as_frame=True)
df_iris = iris.frame
df_iris.columns = ['sl', 'sw', 'pl', 'pw', 'target']

# Pooled
df_iris[['sl', 'sw']].corr().iloc[0, 1]   # -0.109

# Per species
for t in [0, 1, 2]:
    r = df_iris[df_iris.target == t][['sl', 'sw']].corr().iloc[0, 1]
    print(f"Species {t}: r = {r:.3f}")
# Species 0: r = 0.743
# Species 1: r = 0.526
# Species 2: r = 0.457
```

---

## Key Formulas Summary

| Statistic | Population formula | Sample formula | Units | Range |
|-----------|-------------------|----------------|-------|-------|
| E(X) | (1/n) Σ xᵢ | same | like X | any |
| Var(X) | (1/n) Σ (xᵢ−x̄)² | (1/n−1) Σ (xᵢ−x̄)² | X² | ≥ 0 |
| σ | √Var(X) | √s² | like X | ≥ 0 |
| cov(X,Y) | (1/n) Σ (xᵢ−x̄)(yᵢ−ȳ) | (1/n−1) Σ ... | X·Y | any |
| r | cov / (σ_X·σ_Y) | same (n cancels) | none | [−1, 1] |

**Running example final results:**
- x̄ = 6h, ȳ = 70pts
- σ_X = √8 ≈ 2.83h, σ_Y = √200 ≈ 14.14pts
- cov = 28 h·pts (pop), 35 h·pts (sample)
- r = 0.700
- Regression: ŷ = 49 + 3.5x, r² = 0.49

---

## Connections to Other Courses

- **Statistical Computing:** z-scores and standardisation reappear when fitting models; understanding var/cov is prerequisite for PCA
- **Mathematical Models:** cov(X,Y) = E(XY) − E(X)E(Y) is a core identity for random variables; Chebyshev's inequality is a probability theorem
- **DS Platform Week 2:** correlation matrix shown on Iris dataset at slides 75–77 — now you know where every number came from
- **RapidMiner (slides 76–77):** the cov and corr matrices use ÷n−1 (Bessel-corrected), matching pandas `.cov()` and `.corr()`
