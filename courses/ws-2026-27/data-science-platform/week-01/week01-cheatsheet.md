# Data Science Platforms — Week 1 Cheat Sheet
**Course:** Data Science Platforms | BHT Berlin WiSe 2026/27

---

## 1. What is Data Science?

Data Science = BI + Business Analytics + IR + Information Theory + KDD + Data Mining + ML + CS

| Term | Question it answers | Example |
|---|---|---|
| Business Intelligence | What happened? | Sales dropped 20% in Q3 |
| Business Analytics | Why? What will happen? | Predicted churn rate next quarter |
| Information Retrieval | Find relevant info? | Search engine ranking |
| Data Mining | What patterns exist? | Fraudsters tend to list in bulk at night |
| Machine Learning | Can we learn it automatically? | Train a model on past fraud cases |
| Data Science | All of the above | End-to-end fraud detection pipeline |

---

## 2. CRISP-DM Process (standard DS workflow)

```
1. Business Understanding  → define KPIs, goals, what does "fraud" mean?
2. Data Understanding      → explore data, distributions, missing values
3. Data Preparation        → clean, normalize, engineer features
4. Modeling                → train algorithm (Decision Tree, kNN, etc.)
5. Evaluation              → check precision/recall against test set
6. Deployment              → push model to production, dashboard for ops team
```
It is a **cycle** — evaluation may send you back to data preparation or even business understanding.

---

## 3. Three Types of Machine Learning

| Type | Data needed | What it does | Fraud example |
|---|---|---|---|
| **Supervised** | Labeled (fraud/legit known) | Learn f: input → output | Train on historical labeled fraud cases |
| **Unsupervised** | No labels | Find hidden structure | Group sellers into risk tiers with no prior labels |
| **Reinforcement** | Reward signal | Agent learns by trial/error | Automated fraud response agent that learns from outcomes |

---

## 4. Key Algorithms (Week 1 level)

### kNN — k-Nearest Neighbors
- **Strategy:** "Who does this look like?"
- Find the k most similar historical cases, let them vote
- No model built — stores all data, computes distance at prediction time
- **k = hyperparameter** you choose (too small = noisy, too large = too broad)
- **Fraud example:** New seller comes in → find 10 most similar sellers by features (account age, price, device, location) → if 7/10 were fraudsters, flag it
- **Weakness:** Slow at scale, can't explain *why* it flagged someone

### Decision Tree (CART)
- **Strategy:** "Run them through a learned ruleset"
- Splits data on whichever feature gives the best **Information Gain** at each step
- Output = a tree of if/else rules you can read and audit
- **Fraud example:** You've written rules like "age < 7 days AND price 70% below market → flag" — Decision Tree learns those rules automatically from labeled data
- **Weakness:** Overfits easily (memorizes training data) → solved by Random Forest (ensemble of trees)

### Naive Bayes
- **Strategy:** "Score them probabilistically"
- Uses Bayes' theorem to combine signals into a fraud probability score
- "Naive" = assumes features are independent (not true in reality, but works well in practice)
- **Fraud example:** Your underpricing model outputs a probability score (0.87 = likely fraud) — Naive Bayes is the simplest version of that
- Output = probability distribution → you pick a threshold to make a hard decision

### Hard vs Soft Classification
| | Hard | Soft |
|---|---|---|
| Output | Single class ("fraud") | Probability ("87% fraud") |
| Example | kNN | Naive Bayes |
| Use case | When you need a binary decision | When you need a risk score |

---

## 5. Entropy & Information Gain

**Entropy** = measure of disorder/uncertainty in a dataset

- High entropy = mixed dataset (50% fraud, 50% legit) → hard to decide
- Low entropy = mostly one thing (95% legit) → easy to decide
- Formula: H(X) = -Σ P(x) · log P(x)

**Information Gain** = how much does splitting on a feature reduce entropy?

- Used in Decision Trees to choose which feature to split on first
- Feature with highest Information Gain = best split = goes at the top of the tree
- **Fraud example:** Does splitting on "account age < 7 days" clean up the data better than splitting on "listing count > 50"? Whichever gives purer groups = higher IG = used first

---

## 6. Evaluation Metrics

### Confusion Matrix
```
                  Predicted YES    Predicted NO
  Actual YES          TP               FN        ← missed fraud = FN
  Actual NO           FP               TN        ← false alarm = FP
```

| Metric | Formula | Question |
|---|---|---|
| **Accuracy** | (TP + TN) / all | How often correct overall? |
| **Precision** | TP / (TP + FP) | When flagged, how often actually fraud? |
| **Recall** | TP / (TP + FN) | Of all real fraud, how much did we catch? |

### The Precision-Recall Tradeoff
- Tighten threshold → higher precision, lower recall (fewer flags, more misses)
- Loosen threshold → higher recall, lower precision (catch more fraud, more false alarms)
- **In fraud:** usually prioritize recall (catch fraud) but not at the cost of blocking huge numbers of legit users

### Why accuracy alone is misleading
If 1% of transactions are fraud, a model that always predicts "legit" gets **99% accuracy** but catches **zero fraud**. Always check precision and recall when classes are imbalanced — which they always are in fraud.

---

## 7. Three Datasets

| Dataset | Purpose |
|---|---|
| **Training set** | Learn model parameters |
| **Validation set** | Tune hyperparameters (e.g. choose k in kNN) |
| **Test set** | Final evaluation only — locked away until the end |

Using the test set during tuning = data leakage = results look better than real-world performance.

---

## 8. Overfitting

Model memorizes training data → performs perfectly on training, poorly on new data.

**Fraud analogy:** You write a rule that catches every fraud case in last month's data perfectly, but next month fraudsters change their pattern and the rule misses everything. The rule was overfit to old patterns.

---

## 9. Software Platforms (this course uses RapidMiner)

| Platform | Notes |
|---|---|
| **RapidMiner** | Visual workflow, 1500+ operators — used in this course |
| KNIME | Open-source alternative |
| Dataiku | Industry leader, cloud |
| Azure ML | Microsoft cloud |
