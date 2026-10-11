# Data Science Platforms — Week 1 Review Quiz

---

## Q1 — Confusion Matrix (Spam Filter)

100 emails: 30 are spam. Model catches 20 real spam, misses 10, wrongly flags 5 legit emails as spam.

Fill in TP, FP, FN, TN and calculate Accuracy, Precision, Recall.

**Answer:**

| | Predicted Spam | Predicted Not Spam |
|---|---|---|
| **Actually Spam** | TP = 20 | FN = 10 |
| **Actually Not Spam** | FP = 5 | TN = 65 |

- Accuracy = (20 + 65) / 100 = **85%**
- Precision = 20 / (20 + 5) = **80%**
- Recall = 20 / (20 + 10) = **67%**

TN = 65 because 70 legit emails total, 5 wrongly flagged → 70 - 5 = 65 left alone correctly.

---

## Q2 — ML Type Classification

Match each scenario to: Supervised / Unsupervised / Reinforcement

a) Bank groups customers by spending habits — no predefined categories
b) A system learns to play chess by winning/losing
c) Model predicts house prices from historical labeled data
d) Recommendation engine finds similar products with no labels

**Answers:**
- a) **Unsupervised** — no labels, just finding natural groups
- b) **Reinforcement** — learns from reward signal (win/lose)
- c) **Supervised** — labeled training data (known prices)
- d) **Unsupervised** — similarity without labels

---

## Q3 — CRISP-DM Order

Put in correct order:
- Deploy a dashboard for stakeholders
- Clean missing values and normalize columns
- Define KPIs and business goals
- Train a decision tree model
- Explore data distributions and correlations
- Check accuracy against a test set

**Answer (correct order):**
1. Define KPIs and business goals ← Business Understanding
2. Explore data distributions and correlations ← Data Understanding
3. Clean missing values and normalize columns ← Data Preparation
4. Train a decision tree model ← Modeling
5. Check accuracy against a test set ← Evaluation
6. Deploy a dashboard for stakeholders ← Deployment

---

## Q4 — True or False

**a) Entropy is highest when all outcomes are equally likely — TRUE**

A fair coin (50/50) = maximum uncertainty = maximum entropy. A coin that always lands heads = zero uncertainty = entropy 0. Maximum disorder = maximum entropy.

**b) Information Gain is used in kNN — FALSE**

Information Gain is used in **Decision Trees** to pick which feature to split on. kNN builds no model — it finds the k nearest neighbors and lets them vote. No splitting involved.

**c) A soft classifier always outputs a single class — FALSE**

Soft classifier outputs a probability distribution: e.g. "70% fraud, 30% legit." Hard classifier outputs a single class. Naive Bayes is soft — you get probabilities, not just a yes/no.

**d) The test set should be used to tune hyperparameters — FALSE**

That's the **validation set's** job. The test set is locked away until the very end. Using it during tuning = data leakage = your results look better than they really are in the real world.
