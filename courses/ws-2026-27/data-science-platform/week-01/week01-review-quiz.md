# Data Science Platforms — Week 1 Review Quiz
**Course:** Data Science Platforms | BHT Berlin WiSe 2026/27

---

## Q1 — Confusion Matrix

A fraud model is tested on 100 transactions. 30 are actually fraud.
The model correctly catches 20 fraud cases, misses 10, and wrongly flags 5 legit transactions as fraud.

Fill in the confusion matrix and calculate Accuracy, Precision, and Recall.

**Answer:**

| | Predicted FRAUD | Predicted LEGIT |
|---|---|---|
| **Actually FRAUD** | TP = 20 | FN = 10 |
| **Actually LEGIT** | FP = 5 | TN = 65 |

- TN = 65 because: 70 legit transactions total, 5 wrongly flagged → 70 - 5 = 65 correctly left alone
- **Accuracy** = (20 + 65) / 100 = **85%**
- **Precision** = 20 / (20 + 5) = 20/25 = **80%** → of everything flagged, 80% was real fraud
- **Recall** = 20 / (20 + 10) = 20/30 = **67%** → of all real fraud, we only caught 67%

**Key insight:** 85% accuracy sounds good, but we missed 33% of fraud. In a real fraud system that's 10 fraudsters slipping through per 100 cases — unacceptable. Always look at recall in fraud, not just accuracy.

---

## Q2 — ML Type Classification

Match each to: Supervised / Unsupervised / Reinforcement

a) A system groups eBay sellers into risk tiers based on behavior — no predefined labels
b) An automated fraud response agent learns which actions reduce fraud losses over time
c) A model predicts whether a new listing is underpriced, trained on historical labeled data
d) A system finds clusters of linked accounts with no prior fraud labels

**Answers:**
- a) **Unsupervised** — no labels, finding natural groups (you've done seller segmentation)
- b) **Reinforcement** — learns from outcome/reward signal (was fraud stopped or not?)
- c) **Supervised** — labeled training data, predict output (your underpricing model at eBay)
- d) **Unsupervised** — no labels, finding structure (linked account graph clustering)

---

## Q3 — CRISP-DM Order

Put in correct order for building a seller risk model:

- Deploy risk scores to ops team dashboard
- Clean missing values, normalize price features
- Define what "high risk seller" means and what the model should output
- Train a Decision Tree on labeled seller data
- Explore distributions of seller age, listing count, price deviation
- Evaluate precision and recall on the test set

**Correct order:**
1. Define what "high risk seller" means ← **Business Understanding**
2. Explore distributions ← **Data Understanding**
3. Clean missing values, normalize ← **Data Preparation**
4. Train a Decision Tree ← **Modeling**
5. Evaluate precision and recall ← **Evaluation**
6. Deploy to ops dashboard ← **Deployment**

---

## Q4 — True or False

**a) Entropy is highest when all outcomes are equally likely — TRUE**

A dataset that is 50% fraud / 50% legit has maximum entropy — you have no idea what to expect. A dataset that is 99% legit has very low entropy — you can already guess before seeing any features.
Fraud analogy: a brand new market with no history = high entropy. A well-understood fraud pattern = low entropy.

**b) Information Gain is used in kNN to decide how to split — FALSE**

Information Gain is used in **Decision Trees** to pick which feature to split on.
kNN builds no model at all — it just stores training data and at prediction time finds the k nearest neighbors and lets them vote. There is no splitting step.

**c) A soft classifier always outputs a single class — FALSE**

Soft = probability distribution ("87% fraud, 13% legit"). Hard = single class ("fraud").
Naive Bayes is soft. Your underpricing model at eBay outputs a score — that's soft classification. You then apply a threshold to make it hard ("above 0.7 = flag").

**d) The test set should be used to tune hyperparameters — FALSE**

The **validation set** is for tuning (e.g. finding the best k in kNN, or the best tree depth).
The test set is locked away until the very end — only touched once to report final performance.
Using the test set during tuning is data leakage: your model has indirectly "seen" the test data and the results are optimistically biased.

---

## Q5 (Bonus) — Algorithm Matching

Match the algorithm to its best description:

a) Finds similar historical cases and lets them vote
b) Learns a tree of if/else rules from labeled data
c) Combines feature signals into a fraud probability using Bayes' theorem
d) Groups sellers into natural clusters without labels

Algorithms: kNN / Decision Tree / Naive Bayes / k-Means

**Answers:**
- a) **kNN** — similarity-based, no model built
- b) **Decision Tree** — learned ruleset, auditable output
- c) **Naive Bayes** — probabilistic scoring model
- d) **k-Means** — unsupervised clustering
