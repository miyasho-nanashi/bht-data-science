# Data Science Platform — Week 8 Lecture Notes
## Information Theory

**BHT Berlin | WS 2026/27 | Nov 23, 2026 | Prof. Dr. P. Erdelt**

---

## Part VII: Tool — Information Theory

Information Theory gives us a rigorous way to measure how much "information" a feature carries — and therefore which features are most useful for predicting a label.

---

## 1. Motivation: Why Do We Need Information Theory?

**Problem:** When selecting features for a model, which attribute is more useful?

Intuition is unreliable. We need a number.

**Key idea:** Useful = reduces uncertainty about the label. If knowing an attribute's value tells you a lot about the class, it has high **Information Gain**.

**Fraud example:** At eBay, ranking seller features by Information Gain tells you whether "account age" or "listing price ratio" is a stronger predictor of fraud. Features with near-zero IG are noise — they don't help the model.

---

## 2. Entropy

**Entropy** measures uncertainty — how "surprising" a random variable is on average.

> **H(X) = −Σ P(x) · log₂ P(x)**

Units: **bits** (when using log base 2).

### Intuition
- If one outcome is certain (P = 1): H = 0 — no surprise, no information
- If all outcomes are equally likely: H is maximum — maximum uncertainty

### Examples

**Fair coin** (H = T = 1/2 each):
> H(X) = −(1/2)log₂(1/2) − (1/2)log₂(1/2) = 1 bit

**Biased coin** (H = 9/10, T = 1/10):
> H(X) = −(9/10)log₂(9/10) − (1/10)log₂(1/10) ≈ 0.469 bits

Lower entropy — less uncertain because we expect Heads most of the time.

**Three equally likely labels** (green/red/blue, 1/3 each):
> H(Label) = −3 · (1/3)log₂(1/3) = log₂(3) ≈ 1.585 bits

---

## 3. Joint Entropy

The entropy of two variables together:
> **H(X, Y) = −Σ Σ P(x, y) · log₂ P(x, y)**

If X and Y are independent: H(X, Y) = H(X) + H(Y)
If Y is fully determined by X: H(X, Y) = H(X)

---

## 4. Conditional Entropy

How much uncertainty in X remains after you know Y?

> **H(X | Y) = Σ P(y) · H(X | Y = y)**

Equivalent formula:
> **H(X | Y) = H(X, Y) − H(Y)**

This is the **residual uncertainty** after the information in Y has been used.

---

## 5. Mutual Information (Information Gain)

> **I(X; Y) = H(X) − H(X | Y)**

This is the reduction in uncertainty about X when we learn Y.

In the context of feature selection:
> **I(A; Label) = H(Label) − H(Label | A)**

**High IG** → knowing this attribute tells you a lot about the label → useful feature  
**Low IG** → knowing this attribute barely helps → potentially useless

**Symmetry:** I(X; Y) = I(Y; X) — mutual information is symmetric.

---

## 6. Worked Example: Exercise 7 Dataset

Three rows, two attributes, one label:

| A1 | A2 | Label |
|------|-------|-------|
| small | light | green |
| medium | heavy | red |
| big | heavy | blue |

### Step 1: H(Label)

All 3 labels are distinct, each with probability 1/3:
```
H(Label) = −3 × (1/3)·log₂(1/3) = log₂(3)
```

### Step 2: H(A1)

All 3 A1 values are unique (small, medium, big), each with probability 1/3:
```
H(A1) = −3 × (1/3)·log₂(1/3) = log₂(3)
```

### Step 3: H(A2)

A2 has: light → 1 row (1/3), heavy → 2 rows (2/3):
```
H(A2) = −(1/3)·log₂(1/3) − (2/3)·log₂(2/3)
       = (1/3)·log₂(3) + (2/3)·log₂(3/2)
       = log₂(3) − 2/3
```

### Step 4: Joint entropy H(A1, Label) and H(A2, Label)

**H(A1, Label):** Every (A1, Label) pair is unique — 3 equally probable combinations:
```
H(A1, Label) = log₂(3)
```

**H(A2, Label):** Pairs are (light, green), (heavy, red), (heavy, blue) — each unique, each probability 1/3:
```
H(A2, Label) = −3 × (1/3)·log₂(1/3) = log₂(3)
```

### Step 5: Conditional entropy H(Label | A1) and H(Label | A2)

**H(Label | A1)** = H(A1, Label) − H(A1) = log₂(3) − log₂(3) = **0**

A1 perfectly predicts the label — zero residual uncertainty.

**H(Label | A2)** = H(A2, Label) − H(A2) = log₂(3) − (log₂(3) − 2/3) = **2/3**

Knowing A2 = heavy still leaves two possible labels (red or blue) — uncertainty remains.

Verification by definition:
```
H(Label | A2 = light) = 0           (only 1 possible label: green)
H(Label | A2 = heavy) = −2×(1/2)·log₂(1/2) = 1

H(Label | A2) = P(light)·0 + P(heavy)·1 = (1/3)·0 + (2/3)·1 = 2/3  ✓
```

### Step 6: Information Gain

```
I(A1; Label) = H(Label) − H(Label|A1) = log₂(3) − 0 = log₂(3) ≈ 1.585 bits

I(A2; Label) = H(Label) − H(Label|A2) = log₂(3) − 2/3 ≈ 0.918 bits
```

**A1 has higher Information Gain** (log₂(3) > log₂(3) − 2/3).

A1 is a perfect predictor of Label (every value is unique). A2 is a weaker predictor because A2 = "heavy" is shared by two different classes.

---

## 7. Summary Table

| Quantity | A1 | A2 |
|----------|----|----|
| H(·) | log₂(3) | log₂(3) − 2/3 |
| H(·, Label) | log₂(3) | log₂(3) |
| H(Label \| ·) | 0 | 2/3 |
| I(·; Label) | **log₂(3)** | **log₂(3) − 2/3** |

---

## 8. Information Gain in RapidMiner (Exercise 7b)

**Operator:** `Weight by Information Gain` — found under Feature Weighting.

Takes an ExampleSet with a label attribute and outputs a **Weight Table** ranking attributes by their Information Gain with respect to the label.

Process structure:
```
Retrieve (3-row table)
  → Weight by Information Gain
       → Weight Table (verify A1 > A2 in IG)
```

To input the 3-row table manually in RapidMiner: use `Create Example Set` or load the data.csv file.

**Expected result:** A1 gets higher weight than A2, confirming the hand calculation.

---

## Key Formulas Summary

| Formula | What it's for |
|---------|---------------|
| H(X) = −Σ P(x)·log₂P(x) | Entropy (uncertainty of X) |
| H(X, Y) = −ΣΣ P(x,y)·log₂P(x,y) | Joint entropy |
| H(X\|Y) = H(X, Y) − H(Y) | Conditional entropy |
| I(X; Y) = H(X) − H(X\|Y) | Mutual information / Information Gain |
| I(X; Y) = H(X) + H(Y) − H(X, Y) | Alternative IG formula |
