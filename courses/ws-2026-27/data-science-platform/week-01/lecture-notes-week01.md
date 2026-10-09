# Data Science Platforms — Week 1 Lecture Notes
**Course:** Data Science Platforms (combined module with Business Intelligence)
**Instructors:** Prof. Dr. P. Erdelt, L. Liu
**Institution:** BHT Berlin, WiSe 26/27

---

## Course Info
- **Credits:** 5 ECTS = 150h (68h seminars + 82h self-study, 17 weeks)
- **Grade:** One combined final grade for BI + Data Science Platforms
- **Exam:** Group project (2 people) — implement a data science project on a platform
- **Exercises:** Recommended, not graded

---

## Key Math: Probability & Information Theory

### Probability (Handout)
- **Probability Measure** P: Σ → [0,1] — P(Ω)=1, P(∅)=0, additive for disjoint events
- **Expected Value:** E(X) = Σ x·P(X=x)
- **Independent Events:** P(A∩B) = P(A)·P(B)
- **Conditional Probability:** P(B|A) = P(A∩B) / P(A)
- **Bayes Theorem:** P(A|B) = P(B|A)·P(A) / P(B)

### Information Theory (Handout)
- **Information of outcome:** I(x) = -log P(x) — certain event = 0 bits, impossible = ∞ bits
- **Entropy:** H(X) = E(I(X)) = Σ I(x)·P(x) — average surprise/disorder
- **Conditional Entropy:** H(X|Y) = H(X,Y) - H(Y)  ← chain rule
- **Mutual Information (Transinformation):** I(X,Y) = H(X) - H(X|Y)
- **Information Gain:** ig(X,Y) = I(X,Y)  ← used in Decision Trees
- **Information Gain Ratio:** igr(X;Y) = I(X,Y) / H(Y)

---

## Terminology Map

| Term | Focus | Goal |
|---|---|---|
| Business Intelligence | IT + in-house data → decisions | What happened? |
| Business Analytics | BI + stats + predictive modeling | Why? What will happen? |
| Information Retrieval | Find/rank documents | Find relevant info |
| Information Theory | Quantify information | Measure information content |
| KDD | Discover knowledge from data | New valid knowledge |
| Data Mining | Automated pattern detection | Find/explain patterns |
| Machine Learning | Learn from data without explicit programming | New abilities for machines |
| Data Science | **All of the above combined** | Everything |

---

## CRISP-DM Process

```
Business Understanding → Data Understanding → Data Preparation
        ↑                                              ↓
   Deployment    ←    Evaluation    ←       Modeling
```

1. **Business Understanding** — know the terms, KPIs, objectives
2. **Data Understanding** — explore schema, statistics, distributions
3. **Data Preparation** — wrangle, blend, cleanse
4. **Modeling** — apply ML algorithm
5. **Evaluation** — validate if goal is reached
6. **Deployment** — report to customer

---

## Data Exploration Roadmap

1. Structure data as table (rows = instances, columns = attributes)
2. Know data types: Nominal (binominal/polynominal), Numeric (integer/continuous), Ordinal
3. Central points: **Mean**, **Median**, **Mode** — Spread: **Range**, **Std Dev**
4. Visualize: Bar charts (categorical), Histograms (continuous), Box plots
5. Watch for: Outliers, Missing values, Skew
6. Relationships: Correlation matrix, Covariance matrix, Scatter plots

**Pearson's Correlation:** ρ(X,Y) = cov(X,Y) / (σ_X · σ_Y)

---

## Machine Learning Overview

### Supervised Learning (labeled data)
Learn f: {input} → {output}

| Type | Goal | Example algorithms |
|---|---|---|
| Regression | Predict real value | Linear/Logistic/Polynomial Regression |
| Classification | Predict category | kNN, Naive Bayes, Decision Tree, SVM, Neural Nets, Random Forest |

**Hard vs Soft classification:**
- Hard: assign one class
- Soft: output probability distribution over all classes

**Key algorithms:**
- **kNN** — lazy, no model built; k-nearest neighbors vote; hyperparameter = k
- **Naive Bayes** — soft classifier; model = probability table
- **Decision Tree (CART)** — soft classifier; model = tree; split by Information Gain

### Unsupervised Learning (unlabeled data)
Find hidden structure.
- **Cluster Analysis** — group data (k-Means, DBSCAN)
- **Association Analysis** — find rules (Apriori, FP-Growth)
- **Anomaly Detection** — find outliers
- **Dimension Reduction** — reduce attributes

### Reinforcement Learning
Agent learns to maximize reward by taking actions in an environment.

**No Free Lunch theorem:** no algorithm is best for all problems.

---

## Evaluation

**Overfitting:** model memorizes training data, generalizes poorly.

**3 datasets:**
- **Training set** — learn parameters
- **Validation set** — tune hyperparameters
- **Test set** — final evaluation on unseen data (hold back until end)

**Holdout splits:** Linear / Shuffled / **Stratified** (preserves class distribution)

**Metrics:**
- **Accuracy** = correct / all
- **RMSE** = sqrt(Σ(predicted - actual)² / n)

**Confusion Matrix (binary):**
```
                  observed yes | observed no
  predicted yes       TP       |     FP       → Precision = TP/(TP+FP)
  predicted no        FN       |     TN
                    Recall             Accuracy
```
- **Accuracy** = (TP+TN)/(TP+FP+TN+FN)
- **Precision** = TP/(TP+FP) — of predicted positives, how many correct?
- **Recall** = TP/(TP+FN) — of actual positives, how many caught?

---

## Software Platforms (Gartner Magic Quadrant)

| Platform | Type | Notes |
|---|---|---|
| **RapidMiner Studio** | Visionary | Java, 1500+ operators, TU Dortmund origin, Altair since 2022 — **used in this course** |
| KNIME | Visionary | Java, open-source, Uni Konstanz |
| Orange | — | Python/C++, Uni Ljubljana, part of Anaconda |
| Alteryx | Challenger | Cloud-based |
| Dataiku | Leader | End-to-end, cloud + Kubernetes |
| Azure ML | Visionary | Microsoft, cloud |

**RapidMiner license:** https://my.rapidminer.com/nexus/account/index.html#licenses/request

---

## Raw slides text saved in: raw-slides-text.txt
