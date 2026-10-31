# Data Science Platform — Week 4
**Improve Confidence: Evaluation + Sampling and Validation**
Prof. Dr. Peter Erdelt | BHT Berlin | Oct 26, 2026 (Monday)
Slides ~110–146

---

## Key Concepts This Week

- **Accuracy** — the fraction of correct predictions; only meaningful relative to a baseline (e.g. always predict majority class)
- **Confusion matrix** — breaks accuracy into per-class detail; reveals *what* the model gets wrong, not just how often
- **Precision & Recall** — derived from the confusion matrix; capture the tradeoff between false positives and false negatives
- **Overfitting** — training too close to the data; model memorises noise instead of learning patterns; training accuracy ≫ test accuracy
- **Holdout (Split Validation)** — simplest validation; requires **stratified** splitting when classes are imbalanced or ordered
- **Cross Validation (k-fold)** — k runs, each fold as the held-out test set once; averages k performance estimates + gives variance
- **Bootstrap Validation** — samples with replacement; good for small datasets; each bootstrap run leaves ~37% of rows out-of-bag
- **Bias/Variance tradeoff** — complex models → low bias, high variance; simple models → high bias, low variance

**This week in the lab:** Exercise 2 (kNN workflow on Iris) and Exercise 3 (Split, Cross, Bootstrap Validation).

---

## 1. Recap — Evaluation of Classification (Part II close)

### Accuracy

The most basic performance metric:
```
Accuracy = (Number of correct predictions) / (Total predictions)
         = (TP + TN) / (TP + TN + FP + FN)
```

**Why accuracy alone isn't enough:**
- Iris (150 balanced rows, 3 classes) → majority-class baseline = 33.3%
- Email spam (1% spam) → a "never spam" classifier gets 99% accuracy but is useless

**RMSE (for regression, not classification):**
```
RMSE = √( (1/n) Σ (yᵢ − ŷᵢ)² )
```
Lower is better; penalises large errors more than small ones.

### Confusion Matrix

For **binary** classification (Spam / Not Spam):

|                  | Predicted Positive | Predicted Negative |
|------------------|-------------------|-------------------|
| **Actually Pos** | TP (True Positive)  | FN (False Negative) |
| **Actually Neg** | FP (False Positive) | TN (True Negative)  |

For **multiclass** (e.g. Iris — Setosa / Versicolor / Virginica), the matrix is 3×3. Diagonal = correctly classified. Off-diagonal = errors.

**Iris example with kNN k=5, stratified 60/40 split:**
```
                Setosa  Versicolor  Virginica
Setosa            20         0          0
Versicolor         0        18          2
Virginica          0         2         18
```
Accuracy = (20+18+18)/60 = 56/60 ≈ 93.3%. All errors are Versicolor ↔ Virginica (they overlap in feature space). Setosa is always identified perfectly.

### Derived Metrics (from confusion matrix)

These are defined for one class at a time (treat it as "Positive", everything else as "Negative"):

| Metric | Formula | Meaning |
|--------|---------|---------|
| Precision | TP / (TP + FP) | Of everything I labelled positive, how many were actually positive? |
| Recall (Sensitivity, TPR) | TP / (TP + FN) | Of all actual positives, how many did I catch? |
| Specificity (TNR) | TN / (TN + FP) | Of all actual negatives, how many did I correctly call negative? |
| False Positive Rate (FPR) | FP / (FP + TN) | Of all actual negatives, how many did I wrongly flag? |
| F1 Score | 2 × (Precision × Recall) / (Precision + Recall) | Harmonic mean; useful when you want a single number that balances both |

**Fraud example:** At eBay, catching every fraudulent seller (high recall) matters more than avoiding false positives — a missed fraud ring does more damage than a wrongly suspended legitimate seller. But FPR matters too: constantly flagging good sellers hurts the business. The actual threshold is set by the business cost matrix (cost of false positive vs cost of false negative).

**Key tradeoff:** Raising the fraud score threshold → higher precision, lower recall. Lowering it → higher recall, lower precision. There's no free lunch.

---

## 2. The Core Problem — Overfitting

### What it is

Overfitting happens when a model **memorises the training data** rather than learning the underlying pattern. It performs brilliantly on training data but fails on new data.

```
Training accuracy >> Test accuracy  →  overfitting
Training accuracy ≈ Test accuracy   →  healthy
Training accuracy << Test accuracy  →  (very rare, almost impossible)
```

### The kNN k=1 case

With k=1 on training data:
- Every point's nearest neighbour is **itself**
- Every prediction is perfect → training accuracy = 100%
- On test data: the model is too sensitive to noise → lower accuracy

With k=5:
- Majority vote over 5 neighbours smooths out noise
- Training accuracy drops slightly; test accuracy is closer to training accuracy

**Exercise 3 observation:** kNN k=1 gave 96.00% ±3.44% in cross-validation; k=10 gave 97.33% ±3.44%. The slight edge for k=10 confirms that more neighbours = less overfitting on this dataset.

### Underfitting vs Overfitting

| | Bias | Variance | Symptom |
|--|------|----------|---------|
| **Underfitting** | High | Low | Model too simple; misses the real pattern |
| **Overfitting** | Low | High | Model too complex; fits noise |
| **Just right** | Low | Low | Generalises well |

The goal of validation is to **measure** the gap between training and test performance so you can tune model complexity.

### Fraud/risk analogy

Manual fraud rules at eBay are **too specific** (overfitting): "flag accounts created on Tuesdays from IPs in postal code 12345 with username starting with 'q'." Catches a past ring but misses every future one. An ML model that overfits does the same thing — memorises the fraud it saw in training but can't detect new patterns.

---

## 3. The Solution — Proper Validation

The key rule: **evaluate the model on data it has never seen during training.**

This requires splitting your data. The three approaches differ in *how* they split.

### The Three-Way Split (ideal when data is plentiful)

```
All data
    ├─ Training set  (~60–70%) — model learns from this
    ├─ Validation set (~15–20%) — tune hyperparameters (e.g. choose k in kNN)
    └─ Test set      (~15–20%) — final, unbiased performance estimate (touch once)
```

In practice (small datasets), training and validation are combined into a **cross-validation** scheme.

---

## 4. Holdout (Split Validation)

### How it works

Split the data once: e.g. 60% training, 40% test. Train on training set. Evaluate on test set.

**Three split strategies:**

| Strategy | How | When | Risk |
|---------|-----|------|------|
| **Linear** | First 60% = train, last 40% = test | Randomised data | Disasters when data is ordered |
| **Shuffled** | Randomly shuffle rows, then split | General use | Still can skew class ratios by chance |
| **Stratified** | Each class split proportionally | When classes are ordered or imbalanced | Best practice for classification |

### The Iris ordering disaster (Exercise 3)

The Iris CSV is sorted: rows 1–50 = Setosa, 51–100 = Versicolor, 101–150 = Virginica.

With 60/40 **linear** split:
- Training: rows 1–90 = 50 Setosa + 40 Versicolor + 0 Virginica
- Test: rows 91–150 = 10 Versicolor + 50 Virginica

The model barely trained on Virginica. At test time it predicts almost everything as Versicolor → **16.67% accuracy.**

With 60/40 **stratified** split:
- Training: 30 Setosa + 30 Versicolor + 30 Virginica (balanced)
- Test: 20 Setosa + 20 Versicolor + 20 Virginica (balanced)
→ **96.67% accuracy.**

**Rule: always use stratified splitting for classification.**

### Limitations of holdout

- Only one estimate of performance — could be lucky or unlucky depending on which examples ended up in the test set
- No information about **variance** of the estimate
- Wastes data: test examples never contribute to training

---

## 5. Cross Validation (k-fold)

### How it works

1. Divide the dataset into **k equal folds**
2. For each fold i (i = 1 to k):
   - Test on fold i
   - Train on all other k−1 folds
3. Average accuracy over k runs

```
k=10, 150 Iris rows → each fold = 15 rows

Fold 1:  [TEST|TRAIN|TRAIN|TRAIN|TRAIN|TRAIN|TRAIN|TRAIN|TRAIN|TRAIN]
Fold 2:  [TRAIN|TEST|TRAIN|TRAIN|TRAIN|TRAIN|TRAIN|TRAIN|TRAIN|TRAIN]
...
Fold 10: [TRAIN|TRAIN|TRAIN|TRAIN|TRAIN|TRAIN|TRAIN|TRAIN|TRAIN|TEST]

Final accuracy = avg(accuracy₁, accuracy₂, …, accuracy₁₀) ± stddev
```

### What you get that holdout doesn't

- **Mean performance** — k estimates, averaged (more reliable than one)
- **Variance (±)** — how consistent is the model across different subsets?

**Exercise 3 results:**
- k=1: 96.00% ± 3.44%
- k=10: 97.33% ± 3.44%

Both have the same ±3.44% — the variance comes from the data splits, not the k hyperparameter.

### Leave-One-Out (LOO)

Special case: k = n (each row is its own test fold). Maximum use of training data, but very slow and high variance estimate.

### Nested CV (Exercise 3 Task 2c)

For hyerparameter tuning + unbiased final evaluation:
```
Outer Split Validation (60% train / 40% test)
    └─ Inner Cross Validation on the 60% training half
         → tune k, select best model
Apply best model → evaluate on 40% test set
```
Result: test accuracy 96.67%, matching CV-tuned training performance — no overfitting.

---

## 6. Bootstrap Validation

### How it works

1. Draw a sample **of size n** from the dataset **with replacement** (some rows appear multiple times, some not at all)
2. Train on the bootstrap sample
3. Test on the rows **not selected** (out-of-bag rows, ~37% of the dataset)
4. Repeat k times (e.g. 10), average performance

### Why ~37% is always out-of-bag

The probability that a specific row is **not** selected in a single draw from n rows:
```
P(not selected once) = (1 − 1/n)
P(not selected in any of n draws) = (1 − 1/n)ⁿ → 1/e ≈ 36.8% as n→∞
```
So regardless of n, roughly 37% of rows are never seen in training — these become the test set.

### The ratio parameter

In RapidMiner's Bootstrap Validation, `ratio` controls the bootstrap sample size:
- **ratio = 1.0**: bootstrap sample = n rows (same as original dataset size)
- **ratio = 2.0**: bootstrap sample = 2n rows (more duplicates, larger training set)

**Exercise 3 results:** Both ratio=1.0 and ratio=2.0 gave 96.67% on the 40% holdout test set — the held-out test set is independent of the bootstrap ratio, so test accuracy didn't change.

### When to use bootstrap

| Situation | Best choice |
|-----------|-------------|
| Large dataset (n > 1000) | Cross Validation (fast, efficient) |
| Small dataset (n < 100) | Bootstrap (more stable than CV with few folds) |
| Imbalanced classes | Stratified CV or stratified Bootstrap |
| Need variance estimate | Both CV and Bootstrap give it |

**eBay analogy:** Imagine you only have 50 labelled examples of counterfeit listing patterns (because counterfeit is rare and labelling is expensive). Bootstrap lets you train on 50 examples × 10 runs, with controlled diversity via resampling — better than a single 40/10 holdout split.

---

## 7. Bias/Variance Tradeoff

### The fundamental tension

Every machine learning model makes two types of error:

**Bias** — how far is the model's average prediction from the truth? High bias = underfitting. The model is too simple and misses real patterns.

**Variance** — how much does the model's prediction vary if we retrain on slightly different data? High variance = overfitting. The model is too sensitive to the specific training set it saw.

```
Total error ≈ Bias² + Variance + Irreducible noise
```

### How model complexity affects the tradeoff

| Model | Bias | Variance | Example |
|-------|------|----------|---------|
| kNN k=1 | Low | High | Memorises training set |
| kNN k=n | High | Low | Always predicts majority class |
| kNN k=5–10 | Medium | Medium | Sweet spot for Iris |
| Linear model | Potentially high | Low | Underfits non-linear data |
| Deep tree, no pruning | Low | High | Overfits |

### Choosing k in kNN via validation

The validation loop:
1. Train kNN for k=1, 3, 5, 10, 20, …
2. Evaluate each on the validation set (not the test set)
3. Pick the k with highest validation accuracy
4. Evaluate the chosen k **once** on the test set → final unbiased estimate

Cross-validation automates step 2 — it gives you the validation accuracy for each candidate k without burning a separate validation split.

---

## 8. Week 4 Exercises Summary

### Exercise 2 — Basic kNN Workflow (completed)
- Dataset: Iris (150 rows, 4 features, 3 classes)
- Operator: k-NN (k=5), Performance (Classification)
- Key learning: if you train and test on the same data, accuracy is artificially high (k=1 gives 100% on training data)

### Exercise 3 — Sampling and Validation
| Task | Method | Key Result |
|------|--------|-----------|
| 1 | Split Validation k=5 | Linear 16.67% vs Stratified 96.67% |
| 2a | 10-fold CV, k=1 | 96.00% ± 3.44% |
| 2b | 10-fold CV, k=10 | 97.33% ± 3.44% |
| 2c | Nested: CV + holdout | 96.67% on test set |
| 3a | Bootstrap ratio=1.0 | 96.67% |
| 3b | Bootstrap ratio=2.0 | 96.67% |

**Conclusion:** All validation methods converge on ~96–97% for kNN k=10 on Iris. The differences between methods are in how much data is used for training and how much variance the estimate has — not in the underlying model accuracy.

---

## 9. Connections to Other Weeks and Courses

- **Week 2 (DSP):** kNN algorithm intro — this week shows why training accuracy (Exercise 2) is not the same as generalisation accuracy (Exercise 3)
- **Week 3 (DSP):** Confusion matrix first appeared with the Titanic + Iris workflow — this week's evaluation section deepens that (Precision, Recall, FPR)
- **Python for Data Science:** `sklearn.model_selection.cross_val_score`, `train_test_split(stratify=y)` implement exactly the concepts from this week
- **Statistical Computing:** Bias/variance tradeoff is a core statistical concept; bootstrap is also used for confidence intervals (not just model validation)
- **Mathematical Models:** E(error) = Bias² + Variance + σ² (irreducible noise) is a formal decomposition using expectation

---

## Key Formulas

| Formula | What it is |
|---------|-----------|
| Accuracy = (TP+TN) / (TP+TN+FP+FN) | Fraction of correct predictions |
| Precision = TP / (TP+FP) | Of all positive predictions, how many were right |
| Recall = TP / (TP+FN) | Of all actual positives, how many did we catch |
| F1 = 2 × (P × R) / (P + R) | Harmonic mean of Precision and Recall |
| P(out-of-bag) = (1 − 1/n)ⁿ ≈ 1/e ≈ 0.368 | Bootstrap theory — ~37% rows left out each run |
| Error = Bias² + Variance + Noise | Decomposition of model error |
