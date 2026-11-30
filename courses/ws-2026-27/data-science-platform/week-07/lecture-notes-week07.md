# Data Science Platform — Week 7 Lecture Notes
## Bayes Classification

**BHT Berlin | WS 2026/27 | Nov 16, 2026 | Prof. Dr. P. Erdelt**

---

## Part VI: Tool — Probability

Bayes Classification is built on probability theory. This week covers the foundations first, then shows how to build a classifier from them.

---

## 1. Probability Basics

### Core vocabulary

| Term | Symbol | Meaning |
|------|--------|---------|
| Outcome | ω | A single result of an experiment (e.g. a coin flip: ω = Heads) |
| Sample space | Ω | Set of all possible outcomes (e.g. Ω = {Heads, Tails}) |
| Random Variable | X | A function mapping outcomes to values: X: Ω → ℝ |
| Event | A ⊆ Ω | A subset of outcomes (e.g. "Temperature is Hot") |
| Probability Measure | P(A) | A number in [0, 1] assigning likelihood to each event |

**Rules:**
- P(Ω) = 1 (something always happens)
- P(∅) = 0 (the impossible event has zero probability)
- P(A ∪ B) = P(A) + P(B) if A and B are mutually exclusive

**Empirical estimate (from data):**
> P(A) ≈ count(A) / count(total)

Example: 9 of 14 golf days ended in "Play = yes" → P(Play = yes) = 9/14 ≈ 0.643

### Expected Value

The weighted average of all possible values:
> E[X] = Σ x · P(X = x)

Example: fair die → E[X] = 1×(1/6) + 2×(1/6) + ... + 6×(1/6) = 3.5

### Independence

X and Y are independent if knowing one tells you nothing about the other:
> P(X = x, Y = y) = P(X = x) · P(Y = y)

This is the **Naive** assumption in Naive Bayes — assumed, not verified.

---

## 2. Conditional Probability

The probability of A given that B already happened:
> **P(A | B) = P(A ∩ B) / P(B)**

Intuition: you're narrowing the sample space from Ω down to just the outcomes in B.

**Fraud example:** If you already know an account was flagged for unusual login (B), the probability of it also having a compromised payment method (A) is much higher than the baseline P(A).

### Prior vs Posterior

| Type | Notation | Meaning |
|------|----------|---------|
| **Prior** | P(C) | Probability of class C before seeing any features |
| **Likelihood** | P(x\|C) | Probability of observing feature x, given class C |
| **Posterior** | P(C\|x) | Probability of class C after seeing feature x |

---

## 3. Bayes Theorem

Bayes Theorem connects these three:
> **P(C | x) = P(x | C) · P(C) / P(x)**

We want the **posterior** (which class given this instance), computed from:
- Prior P(C): how common is each class overall?
- Likelihood P(x|C): how likely is this feature value for each class?
- Evidence P(x): constant across all classes → we can ignore it for classification

---

## 4. Bayes Classification

### The goal: pick the most probable class

For a new instance with features x = (x₁, x₂, ..., xₙ), predict the class C that maximises the posterior:
> **ĉ = argmax_C P(C | x) = argmax_C P(x | C) · P(C)**

This is called **MAP estimation** (Maximum A Posteriori).

### The Naive Assumption

Computing P(x₁, x₂, ..., xₙ | C) exactly requires a huge table. Instead, Naive Bayes assumes all features are **conditionally independent** given the class:
> P(x₁, x₂, ..., xₙ | C) = P(x₁ | C) · P(x₂ | C) · ... · P(xₙ | C)

This is the "naive" part — it's often wrong in practice, but Naive Bayes still performs well.

**Fraud analogy:** Naive Bayes for mass-registration bot detection treats each signal (email domain, IP country, device fingerprint, registration speed) as if they're independent. They're not — but the classifier still identifies bots well because the signals all point the same direction.

### Training: building the probability table

From the training data:
1. Count how many rows belong to each class → prior probabilities
2. For each feature, count how often each value appears within each class → likelihoods

---

## 5. Worked Example: Golf Dataset

**14 days of golf data**, 4 features, binary class (Play = yes/no)

| Outlook | Temperature | Humidity | Wind | Play |
|---------|-------------|----------|------|------|
| Sunny | Hot | High | Weak | No |
| Sunny | Hot | High | Strong | No |
| Overcast | Hot | High | Weak | Yes |
| Rain | Mild | High | Weak | Yes |
| Rain | Cool | Normal | Weak | Yes |
| Rain | Cool | Normal | Strong | No |
| Overcast | Cool | Normal | Strong | Yes |
| Sunny | Mild | High | Weak | No |
| Sunny | Cool | Normal | Weak | Yes |
| Rain | Mild | Normal | Weak | Yes |
| Sunny | Mild | Normal | Strong | Yes |
| Overcast | Mild | High | Strong | Yes |
| Overcast | Hot | Normal | Weak | Yes |
| Rain | Mild | High | Strong | No |

### Step 1: Prior probabilities

- P(Play = yes) = **9/14** ≈ 0.643
- P(Play = no) = **5/14** ≈ 0.357

### Step 2: Conditional probabilities (likelihood table)

**Outlook:**

| Outlook | P(·\|yes) | P(·\|no) |
|---------|-----------|----------|
| Sunny | 2/9 | 3/5 |
| Overcast | 4/9 | 0/5 |
| Rain | 3/9 | 2/5 |

**Temperature:**

| Temperature | P(·\|yes) | P(·\|no) |
|-------------|-----------|----------|
| Hot | 2/9 | 2/5 |
| Mild | 4/9 | 2/5 |
| Cool | 3/9 | 1/5 |

**Humidity:**

| Humidity | P(·\|yes) | P(·\|no) |
|----------|-----------|----------|
| High | 3/9 | 4/5 |
| Normal | 6/9 | 1/5 |

**Wind:**

| Wind | P(·\|yes) | P(·\|no) |
|------|-----------|----------|
| Weak | 6/9 | 2/5 |
| Strong | 3/9 | 3/5 |

### Step 3: Classify a new instance

**New day:** Sunny, Hot, Normal, Weak — Play?

**Score for yes:**
```
P(yes) × P(Sunny|yes) × P(Hot|yes) × P(Normal|yes) × P(Weak|yes)
= 9/14 × 2/9 × 2/9 × 6/9 × 6/9
= 0.0141
```

**Score for no:**
```
P(no) × P(Sunny|no) × P(Hot|no) × P(Normal|no) × P(Weak|no)
= 5/14 × 3/5 × 2/5 × 1/5 × 2/5
= 0.0069
```

**0.0141 > 0.0069 → Predict: Yes (go play golf!)**

---

## 6. Laplace Correction

**Problem:** Overcast + no = 0 → P(Overcast | no) = 0 → entire product becomes 0.

One zero kills the whole prediction. That's not right — it shouldn't be impossible just because we never observed that combination.

**Fix — Laplace Smoothing:** Add 1 to every count, add k (number of unique values) to denominator:
> P(x | C) = (count(x, C) + 1) / (count(C) + k)

For Outlook with no (5 cases, 3 unique values):
- Overcast | no: (0 + 1) / (5 + 3) = 1/8 instead of 0

This ensures no probability is ever zero.

---

## 7. Gaussian Naive Bayes (Continuous Features)

For numerical features, replace the frequency table with a **Gaussian distribution** fit per class:
> P(xᵢ | C) = (1/√(2π·σ²)) · exp(−(xᵢ − μ)²/(2σ²))

Where μ and σ² are estimated from training data for class C.

**Fraud example:** Account age (days) might follow a Gaussian per risk class — young accounts (μ=15 days for fraud class) vs legitimate accounts (μ=400 days).

---

## 8. Bayes Classifier in RapidMiner

**Operator:** `Naive Bayes` (from the Classification family)

Outputs:
- **Model** (probability table) — connect to Apply Model
- **Distribution Table** — view the learned P(x|C) values directly (this is part of Exercise 6)

Typical process structure:
```
Retrieve Golf → Naive Bayes (training)
                    └→ Distribution Table (verify probabilities)
              → Apply Model → Performance
```

For Exercise 6:
- Load Golf dataset (14 rows)
- Remove label attribute (Play) before reading — or use as label
- Use all 4 nominal attributes as inputs
- Check Distribution Table to verify your hand-calculated probabilities (Step 2 above)

---

## Key Formulas Summary

| Formula | What it's for |
|---------|---------------|
| P(A\|B) = P(A∩B)/P(B) | Conditional probability |
| P(C\|x) = P(x\|C)·P(C)/P(x) | Bayes Theorem |
| ĉ = argmax P(C)·∏P(xᵢ\|C) | Naive Bayes classification rule (MAP) |
| P(x\|C) = (count+1)/(n+k) | Laplace smoothing |
| P(xᵢ\|C) = Gaussian(μ_C, σ_C) | Continuous features |

---

## Exercise 6 Summary (what you need to do)

1. **Load** the Golf dataset, restrict to nominal attributes
2. **Compute by hand:** the probability table (priors + all conditionals)
3. **Train** Naive Bayes in RapidMiner
4. **Verify:** check Distribution Table matches your hand calculations
5. **Apply by hand:** classify a new instance using MAP estimation
6. **Verify:** check RapidMiner's prediction matches your hand calculation
