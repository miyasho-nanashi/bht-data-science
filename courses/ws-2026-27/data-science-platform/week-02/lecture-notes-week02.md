# Data Science Platforms — Week 2
**BHT Berlin | WS 2026/27 | Prof. Dr. P. Erdelt | Oct 12, 2026**

---

## Overview

This week establishes the two foundations that everything else in the course builds on:
1. **CRISP-DM** — the standard workflow for any DS/ML project
2. **kNN** — the first classification algorithm, used to learn how the full workflow feels in RapidMiner

---

## 1. The Data Science Workflow — CRISP-DM

CRISP-DM (Cross-Industry Standard Process for Data Mining) is the industry-standard lifecycle for ML projects. It has 6 phases:

```
Business Understanding
        ↓
Data Understanding
        ↓
Data Preparation
        ↓
Modeling
        ↓
Evaluation
        ↓
Deployment
```

Critically, the arrows go both ways — you often loop back. Real projects are not linear.

### What each phase means

| Phase | Question | Example (fraud context) |
|---|---|---|
| Business Understanding | What problem are we solving? | "Reduce account-level abuse rate by 10%" |
| Data Understanding | What data do we have? Is it usable? | Explore signals: IP, device, email domain, behavior |
| Data Preparation | Clean, transform, feature engineer | Normalize spend velocity, encode categorical signals |
| Modeling | Train algorithm(s) | Train a scorer on labeled abuse accounts |
| Evaluation | Does the model actually solve the business problem? | Check precision/recall, not just accuracy |
| Deployment | Ship it | Push scorer into the rule/model pipeline |

> The fraud and abuse detection work at AWS follows CRISP-DM almost exactly — you had Business Understanding (abuse KPIs), Data Preparation (feature pipelines), Modeling (abuse scorers), and Deployment (rule/model stack).

---

## 2. ML Taxonomy

### By learning style

| Type | What it needs | Example |
|---|---|---|
| **Supervised** | Labeled training data (input → correct output) | Classify iris species, predict fraud |
| **Unsupervised** | No labels — find structure in data | Cluster sellers by behavior |
| **Reinforcement** | Agent learns by reward/penalty | Game-playing bots, dynamic pricing |

### By output type (supervised only)

| Task | Output | Example |
|---|---|---|
| **Classification** | Discrete class label | Fraud / Not fraud, Iris species |
| **Regression** | Continuous number | Predicted transaction amount |

The iris exercise today is **multiclass classification** — 3 possible classes (Setosa, Versicolor, Virginica), not just binary.

---

## 3. kNN — k-Nearest Neighbors

kNN is the simplest classification algorithm. No training phase — it just memorizes the data and classifies by looking at neighbors.

### How it works

1. You have a new data point (unknown label)
2. Find the **k** closest training examples (by distance)
3. Take a **majority vote** of their labels
4. Assign that label to the new point

### The key parameter: k

- **k=1**: Classify by the single nearest neighbor. Very sensitive to noise — one outlier changes the result.
- **k=5**: Vote across 5 nearest neighbors. More robust, but may smooth out real boundaries.

> At eBay, linked-account detection works on a similar principle: a new seller that is "close to" known fraud ring members in feature space (shared device, IP subnet, email pattern) gets flagged — essentially kNN thinking applied to graph neighbors.

### Distance

Usually **Euclidean distance** in feature space:

```
distance = √((x₁-x₂)² + (y₁-y₂)² + ...)
```

All features must be on similar scales — **normalization matters** for kNN.

### Variables, Parameters, Hyperparameters

| Term | What it is | In kNN |
|---|---|---|
| **Variable** | The input data features | Sepal length, petal width, etc. |
| **Parameter** | Learned from data (fitted) | The stored training examples themselves |
| **Hyperparameter** | Set by you before training | `k` — the number of neighbors |

---

## 4. Evaluation: Confusion Matrix

A confusion matrix shows where the model gets it right and where it makes mistakes.

### Binary case (simplified)

|  | Predicted: Positive | Predicted: Negative |
|---|---|---|
| **Actual: Positive** | TP (True Positive) | FN (False Negative) |
| **Actual: Negative** | FP (False Positive) | TN (True Negative) |

### Multiclass case (iris has 3 classes)

The matrix expands: each row = actual class, each column = predicted class. Diagonal = correct predictions.

### Key metrics

| Metric | Formula | What it tells you |
|---|---|---|
| **Accuracy** | (TP + TN) / total | Overall correctness |
| **Precision** | TP / (TP + FP) | Of all predicted positives, how many were right? |
| **Recall** | TP / (TP + FN) | Of all actual positives, how many did we catch? |

> In fraud detection: Precision = "are our fraud flags accurate?" Recall = "are we catching all the fraudsters?" Usually there's a tradeoff — you tune the threshold based on business cost.

---

## 5. RapidMiner — The Course Tool

RapidMiner is a visual data science platform — you build workflows by dragging and connecting **operators** (blocks).

### Core operators for today's exercise

| Operator | What it does |
|---|---|
| `Read CSV` / `Retrieve` | Load a dataset |
| `Statistics` | Summary stats per attribute (min, max, mean, std dev) |
| `k-NN` | Train and apply kNN classifier |
| `Apply Model` | Apply a trained model to new data |
| `Performance` | Calculate accuracy, confusion matrix |
| `Generate Attributes` | Create new computed columns |
| `Filter Examples` | Subset rows by condition |

### Typical modeling workflow in RapidMiner

```
Load Data → Split Data → Train Model → Apply Model → Evaluate Performance
```

---

## Summary

| Concept | One-liner |
|---|---|
| CRISP-DM | 6-phase workflow; loops are normal |
| Supervised learning | Learn from labeled examples |
| Classification vs Regression | Discrete label vs continuous number |
| kNN | Classify by majority vote of k nearest neighbors |
| k (hyperparameter) | Set before training; controls sensitivity vs robustness |
| Confusion matrix | Grid of actual vs predicted — shows where errors happen |
| Accuracy | Overall correctness; misleading for imbalanced data |
