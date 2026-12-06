# Data Science Platform — Week 10 Lecture Notes
## Imbalanced Data & Refined Workflow

**BHT Berlin | WS 2026/27 | Dec 7, 2026 | Prof. Dr. P. Erdelt**

> **Coverage note:** This is the final content of DS-Platforms.pdf.
> Part IX = pp. 288–310 | Part X = pp. 311–322 | Part XI = Literature only

---

## Part IX: Application — Imbalancy

Real-world datasets are rarely balanced. This part covers how imbalanced data breaks naive evaluation and what to do about it.

---

## 1. The Problem: Imbalanced Data

**Definition:** Data is **imbalanced** when class proportions are clearly unequal.

**Common use cases:**

| Domain | Majority class | Minority class |
|--------|---------------|----------------|
| Spam filter | SPAM (lots of it) | Ham (legitimate email, rare) |
| Medicine | Healthy people | Disease occurrence |
| Fraud detection | Legitimate transactions | Fraudulent ones |
| Catastrophes / malfunctions | Normal operation | Breakdown |

### The 99% Accuracy Trap

If 99% of your data is SPAM, a classifier that always predicts SPAM achieves 99% accuracy — without learning anything.

**Accuracy is useless on imbalanced data.**

---

## 2. Terminology: Positive vs Negative Class

By convention:
- **Positive class** = the interesting thing you're trying to detect = rare = your hypothesis
- **Negative class** = the normal situation = common = null hypothesis

*(Note: this convention can be reversed depending on context.)*

**Fraud example:** Positive = fraudulent transaction (rare, interesting). Negative = legitimate transaction (common, normal).

---

## 3. How to Evaluate Imbalanced Classifiers

Don't use accuracy. Use these instead:

**From Information Retrieval:**
| Metric | Formula | Focus |
|--------|---------|-------|
| Precision | TP / (TP + FP) | Quality: when you flag something, is it real? |
| Recall | TP / (TP + FN) | Coverage: how many real positives did you find? |

**From Statistical Tests:**
| Metric | Formula | Also called |
|--------|---------|-------------|
| Sensitivity | TP / (TP + FN) | TPR, Recall |
| Specificity | TN / (TN + FP) | TNR |
| Error Type I | FP / (TN + FP) = FPR | False alarm rate = 1 − Specificity |
| Error Type II | FN / (TP + FN) = FNR | Miss rate = 1 − Sensitivity (Recall) |

**Key relationship:**
- Error Type I = α (false positive rate)
- Error Type II = β (false negative rate)

**Threshold-independent tools:** ROC curve, AUC, Lift chart.

---

## 4. Imbalanced Costs

Even if your data is balanced, the **costs** of different errors may not be.

**Definition:** We have **imbalanced costs** when Error Type I and Error Type II have different consequences.

| Domain | Error Type I (False Positive) | Error Type II (False Negative) |
|--------|------------------------------|-------------------------------|
| Marketing | Waste resources on non-customer | Lose a potential customer |
| Medicine | Unnecessary treatment | Missed diagnosis — serious health consequences |
| Fraud detection | Innocent seller blocked | Fraudster gets through |
| Machinery/safety | Unnecessary shutdown | Equipment breakdown |

**Key insight:** You need to know *which error is more costly* before deciding where to set your threshold.

---

## 5. Treatments for Imbalanced Data

Three main strategies:

### Strategy 1: Oversampling
Add more examples of the minority class (or the costly class) to training:
- Simple: **duplicate** minority class examples
- Advanced: **SMOTE** — generate synthetic minority examples by interpolating between existing ones

**Fraud example:** Duplicate fraudulent transaction records (or use SMOTE) so the model sees enough fraud examples to learn from.

### Strategy 2: Undersampling
Remove some examples of the majority class (or the cheap class) from training:
- Simple: randomly drop majority class examples until classes are more balanced
- Preserves minority class signals but wastes data

### Strategy 3: Adjust the Threshold
Most classifiers output a probability (soft classification). The default threshold is 0.5.

> Lower the threshold → more positives predicted → Recall↑, Precision↓
> Raise the threshold → fewer positives predicted → Recall↓, Precision↑

If FN is costly (missing fraud is expensive), lower the threshold to flag more positives and catch more fraudsters — accept more false alarms.

---

## 6. Ensembler

Ensemble methods combine multiple classifiers. There are three types of **weights** in an ensemble:

| Weight type | Comes from | Used for |
|-------------|-----------|---------|
| **Feature weights** | Feature selection (Information Gain, etc.) | Use only features above threshold, or scale inputs |
| **Example weights** | Misclassification cost | Influence which training examples matter more |
| **Classifier weights** | Classifier performance on validation | Weighted voting — better classifiers vote more |

### Boosting

**Definition:** In Boosting, every classifier C_i learns from the mistakes the previous classifier C_{i−1} made. Classifiers are **not** trained independently.

**Algorithm:**
1. Assign equal weights to all training examples
2. Build a classifier using the current weights
3. After classification:
   - **Increase** weight for misclassified examples
   - **Decrease** weight for correctly classified examples
   - Compute classifier weight based on its accuracy
4. Repeat from step 2 until stopping condition
5. Build final ensemble using votes weighted by classifier weight

**Intuition:** Each new classifier focuses on what the previous one got wrong. The ensemble is a committee of specialists — each specialising in the hard cases.

**Fraud example:** Round 1 learns easy fraud signals (unusual IP, known bad email). Round 2 focuses on the sophisticated fraudsters that Round 1 missed. Round 3 targets the remaining hard cases. Final vote weights Round 1 less (it was weaker on the hard cases).

---

## Part X: Refined Workflow in Data Science

After learning many ML techniques, this part steps back to show the full **production workflow** — a 8-step roadmap from business problem to deployed model.

---

## 7. The Full ML Project Roadmap (Géron, 2017)

### Step 1: Frame the Problem
- Define the **business objective** in business terms
- How will the solution be used (automated decision? human-in-the-loop?)
- What's the current solution / baseline?
- Comparable problems in the literature?
- Frame in ML terms: supervised/unsupervised? Classification/regression?
- Define the **performance metric** (accuracy? AUC? Lift? Precision@K?)
- Identify expertise and assumptions

### Step 2: Get the Data
- List the data you need
- Find data sources
- Check and get **authorisation** (legal, anonymised, GDPR-compliant)
- Prepare workspace / data infrastructure
- Get the data
- **Put aside a held-out test set immediately** — never touch it until the very end

### Step 3: Explore the Data
- Get help from **domain experts**
- Keep a record of your exploration (notebooks, notes)
- Study each attribute: type, distribution, noise, potential usefulness
- Identify the **target label** (and understand its distribution)
- Visualise data
- Study **correlations** between features and label
- Think: how would you solve this manually without ML?
- Identify promising transformations, features to engineer
- Identify what extra data you might need → back to Step 2

### Step 4: Prepare the Data
- Always work on a **copy**, not the original
- **Automate** transformations into reusable functions/subprocesses
- Fix or remove outliers (optional)
- Handle **missing values** (remove rows, fill with zero/mean/median/mode)
- Drop attributes that are not useful
- **Feature engineering**: discretise, decompose, transform, aggregate

### Step 5: Short-List Promising Models
- Having a lot of data? Use only part for initial experiments
- Try **many algorithms** quickly with standard (default) parameters:
  - Decision Tree, kNN, Naive Bayes, Logistic Regression, Random Forest
- Measure and compare with **cross-validation**
- Analyse the most significant features per algorithm
- Analyse types of errors (what's being confused?)
- Reprepare data if needed → back to Step 4
- **Short-list** the best 2–3 models

### Step 6: Fine-Tune the System
- Use all your training data for fine-tuning
- **Treat choices as hyperparameters**: max depth, k, number of trees, etc.
- Use **grid search** or **random search** to explore hyperparameters systematically
- Try **ensemble methods** (combine your short-listed models)
- Only when confident in your final model: evaluate on the **held-out test set**

### Step 7: Present Your Solution
- Document everything you did
- Create a clear presentation — **big picture first**
- Explain why the solution achieves the business objective
- Describe what worked and what didn't
- Communicate key findings for stakeholders

### Step 8: Launch
- **Plug model into production** pipeline
- Write **monitoring code** to track live performance
- **Retrain** models when new data arrives (models drift over time!)

---

## 8. Slide Coverage Summary

Week 10 completes the entire DS-Platforms.pdf slide deck:

| Part | Topic | Slides |
|------|-------|--------|
| I | Data Science Workflow | pp. 1–? |
| II | Basic Workflow | early |
| III | Sampling & Validation | early |
| IV-V | kNN, Decision Trees | mid |
| VI | Tool: Probability (Bayes) | Week 7 |
| VII | Tool: Information Theory | Week 8 |
| VIII | Tool: Information Retrieval + Eval | Week 9 |
| **IX** | **Application: Imbalancy** | **Week 10** |
| **X** | **Refined Workflow** | **Week 10** |
| XI | Literature | — |

**After Week 10: remaining weeks (11–14) are likely project work and exam prep.**

---

## Key Formulas Summary

| Formula | What it's for |
|---------|---------------|
| Error Type I = FPR = FP / (TN + FP) | False alarm rate = 1 − Specificity |
| Error Type II = FNR = FN / (TP + FN) | Miss rate = 1 − Recall/Sensitivity |
| Lift = TP/(TP+FP) ÷ (TP+FN)/(TP+FP+FN+TN) | Improvement over random sampling |
| Boosting: weight_{t+1}(i) ∝ weight_t(i) × f(error) | Upweight misclassified, downweight correct |
