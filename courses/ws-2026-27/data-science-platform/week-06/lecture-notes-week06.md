# Data Science Platform — Week 6
**Improve Models: HPO and Ensembler (Part V)**
Prof. Dr. Peter Erdelt | BHT Berlin | Nov 9, 2026 (Monday)
Slides 168–186

---

## Key Concepts This Week

- **Hyperparameter** — a setting chosen *before* training that controls *how* the learning algorithm runs (e.g. k in kNN, number of trees in Random Forest)
- **Grid Search** — exhaustively test every combination of hyperparameter values; guaranteed to find the best in the grid, but expensive
- **Random Search** — randomly sample hyperparameter combinations; faster than grid search, usually "good enough"
- **Ensemble Learning** — combine multiple classifiers to get better predictions than any single one
- **Voting** — each classifier votes, majority wins; classifiers are independent
- **Bagging** — Bootstrapping + Aggregation; reduces variance (overfitting) by training on different data samples
- **Boosting** — sequential training; each new classifier focuses on what the previous one got wrong

**This week in the lab:** Exercise 5 — HPO on Sonar dataset + Ensemble on Iris.

---

## 1. The Three Levels of a Model's Choices

Before HPO makes sense, the terminology needs to be clear:

| Level | Name | Who sets it | Examples |
|-------|------|------------|---------|
| Things the algorithm estimates from data | **Parameters** | The algorithm, automatically | kNN: none stored; Decision Tree: the split thresholds; Neural Net: the weights |
| Things you configure before training | **Hyperparameters** | You, before training | k in kNN; max depth in Decision Tree; number of trees in Random Forest |
| Things you name in your process | **Variables** | You, in the workflow | Column names, label attribute |

**Key distinction:** Hyperparameters are not learned from data — the algorithm can't set them itself. You have to choose them (or tune them with HPO).

### What counts as a hyperparameter?

Almost every configurable setting is a hyperparameter:
- kNN: k (number of neighbors), distance metric (Euclidean vs Manhattan)
- Decision Tree: max depth, min leaf size, splitting criterion (Gini vs Information Gain)
- SVM: kernel type, C (regularization), gamma
- Random Forest: number of trees, max features per split
- Neural Net: learning rate, number of layers, dropout rate

**What is NOT a hyperparameter:**
- k in k-fold Cross Validation — this is a *validation* choice, not a model setting. CV k controls how you evaluate, not how the model learns.
- The train/test split ratio — same reason.

**eBay example:** When building the seller underpricing detection model, you'd have hyperparameters like "how many features does the tree look at per split" or "how deep can the tree grow." These weren't set by the data — a data scientist chose them (or HPO found them).

---

## 2. Hyperparameter Optimization (HPO)

### The problem HPO solves

Different hyperparameter values give very different model performance. Without HPO, you're guessing. With HPO, you systematically find better values.

**How it works in RapidMiner:**
1. Define a *search space*: a set of values or ranges for each hyperparameter
2. For each combination: train the model (using cross-validation to evaluate)
3. Keep the combination with the best validation performance

The key point: **the test set must remain untouched during HPO.** If you tune hyperparameters using the test set, you've leaked test information into the training process — your performance estimate will be overoptimistic.

### Grid Search

**Idea:** Try every combination of the specified hyperparameter values.

```
Hyperparameter search space:
  k ∈ {1, 3, 5, 7, 10, 15, 20}
  distance ∈ {Euclidean, Manhattan, Chebyshev}

Grid Search tries all 7 × 3 = 21 combinations.
Each combination is evaluated by cross-validation.
```

**Pros:**
- Guaranteed to find the best combination within the grid
- Results are reproducible and interpretable

**Cons:**
- Expensive: 7 values × 3 values = 21 evaluations, each with k-fold CV
- Grows exponentially with more hyperparameters: 7 × 3 × 5 × 4 = 420 evaluations

**When to use:** When you have few hyperparameters and fast models (e.g. kNN, simple Decision Tree), or when you want to fully understand the performance landscape.

### Random Search

**Idea:** Sample random combinations from the hyperparameter space instead of trying all of them.

```
Instead of trying all 420 combinations:
→ Randomly sample 50 combinations
→ Each sample is randomly drawn from the same search space
→ Evaluate each by cross-validation
→ Keep the best
```

**Pros:**
- Much faster than Grid Search (you control how many evaluations to run)
- Empirically works almost as well as Grid Search in practice
- If one hyperparameter doesn't matter much, Grid Search wastes evaluations on it; Random Search naturally spends fewer

**Cons:**
- Not guaranteed to find the global best
- Results vary between runs (unless seed is fixed)

**When to use:** When you have many hyperparameters, slow models, or large datasets. Random Search is the default choice in production ML.

### How to evaluate HPO results

After running Grid/Random Search, you have a table of (hyperparameter settings → performance). How do you read it?

1. **Analyze:** Which hyperparameter has the most impact on performance? Focus tuning budget there.
2. **Visualize:** Plot accuracy vs k (for kNN). The curve tells you if the model is overfitting (best k=1) or if performance plateaus (best k=7–15).
3. **Prefer fast and simple:** If k=5 gives 97.0% and k=50 gives 97.1%, prefer k=5. The difference is noise; the simpler model generalises better.
4. **Prefer robust:** If k=5 gives 97.0% ± 2.0% and k=10 gives 96.8% ± 0.5%, prefer k=10. Lower variance means more reliable performance on unseen data.

**AWS fraud example:** When tuning the abuse detection model at AWS, a decision tree with max_depth=5 might give 96.0% and max_depth=20 might give 96.5%. But the deeper tree overfits to past abuse patterns that have already been patched — the shallower tree is more robust to new patterns.

---

## 3. Ensemble Learning

### The core idea

A single classifier makes mistakes. If you combine many classifiers, their mistakes tend to be different — when you aggregate, errors cancel out and correct predictions reinforce each other.

```
Classifier C1: correct on 80% of cases
Classifier C2: correct on 80% of cases (different mistakes)
Classifier C3: correct on 80% of cases (different mistakes)

Majority vote: correct when at least 2 out of 3 agree
→ Accuracy > 80%  (sometimes much higher)
```

The key requirement: the classifiers must make **different** errors. If they all make the same mistakes, voting doesn't help.

### Method 1: Voting

Each classifier gets one vote. Majority wins. The classifiers:
- Are trained **independently** (no information flows between them)
- Can use **different algorithms** (kNN + Decision Tree + Naive Bayes)
- Can use **different features** or **different training subsets**
- Must be diverse — trained on the same data with the same algorithm usually produces correlated errors

**Voting in RapidMiner:** Vote operator wraps multiple classifiers. Each gets a copy of the data; each produces a label; the Vote operator takes the majority.

**Fraud ring example (eBay):** You build three separate models to detect coordinated seller fraud:
- C1: Graph model detecting shared device IDs
- C2: Behavioral model on listing timing
- C3: Price anomaly model

A seller flagged by at least 2 out of 3 goes to review. Each model has blind spots; voting reduces the chance a sophisticated fraud ring evades all three.

### Method 2: Bootstrapping (recap from Week 4)

Draw a sample **of size n** from the dataset **with replacement**. Some rows appear multiple times; ~37% of rows are never drawn (out-of-bag).

Bootstrapping gives you multiple different training sets from the same original data. This is the data diversity Ensembles need.

### Method 3: Bagging (Bootstrap Aggregation)

**Bagging = Bootstrapping + Aggregation**

1. Create B bootstrap samples from the training data
2. Train one classifier on each bootstrap sample (all classifiers use the **same algorithm**)
3. Aggregate predictions by majority vote (classification) or mean (regression)

```
Training data (n rows)
    ├─ Bootstrap sample 1 → train Classifier C1
    ├─ Bootstrap sample 2 → train Classifier C2
    ├─ Bootstrap sample 3 → train Classifier C3
    ...
    └─ Bootstrap sample B → train Classifier CB

New example → C1 votes, C2 votes, C3 votes, ... CB votes
              → majority vote = final prediction
```

**Why Bagging reduces overfitting:**

A single Decision Tree trained on all the data will learn the idiosyncrasies of that specific dataset (overfitting). Each bootstrap sample is a slightly different version of the data. Each tree overfits to its own bootstrap sample, but their errors are **different** — when you average over B trees, the overfitting cancels out.

Bagging works best when:
- The base classifier has **high variance** (overfits easily — e.g. deep Decision Trees)
- You use the **same algorithm** for all classifiers (so the only source of diversity is the bootstrap sampling)

**Random Forest** is Bagging + Decision Trees + extra randomness (each split only considers a random subset of features). It's one of the best-performing general-purpose algorithms in ML.

**eBay example:** A single deep decision tree for counterfeit image detection might overfit to specific logo patterns from one brand. 500 trees, each trained on a bootstrap sample of images, together are robust — no single visual quirk dominates.

### Method 4: Boosting

**Idea:** Train classifiers **sequentially**. Each new classifier focuses on the examples that the previous one got wrong.

```
Step 1: Train C1 on all data (all weights equal = 1/n)
Step 2: Evaluate C1 — find the misclassified examples
Step 3: Increase the weight of misclassified examples
Step 4: Train C2 on the reweighted data (hard examples matter more now)
Step 5: Evaluate C2 — find its misclassified examples
Step 6: Increase those weights
Step 7: Train C3 on reweighted data
...
Final prediction: weighted vote of all classifiers
```

**Key contrast with Bagging:**

| | Bagging | Boosting |
|--|---------|---------|
| Training order | **Parallel** — all classifiers independent | **Sequential** — each depends on previous |
| Data sampling | Bootstrap (random, equal weight) | Reweighted (misclassified examples upweighted) |
| Goal | Reduce variance (overfitting) | Reduce bias (underfitting) |
| Risk | Less risk of overfitting | Can overfit if too many rounds |

**AdaBoost** is the classic Boosting algorithm. **Gradient Boosting** (XGBoost, LightGBM) is the modern version — extremely effective, often wins Kaggle competitions.

**Fraud detection example (AWS):** Account abuse detection could use Boosting: C1 catches obvious cases (account created with disposable email, immediately high-volume API calls). The cases C1 misses — more sophisticated abuse — get upweighted for C2. C3 learns from C2's failures. By C10, the ensemble is catching abuse patterns that no single classifier could.

---

## 4. When to Use Which Ensemble Method

| Situation | Best choice | Why |
|-----------|-------------|-----|
| Base classifier overfits (high variance) | **Bagging** | Reduces variance by averaging over diverse samples |
| Base classifier underfits (high bias) | **Boosting** | Each round focuses on hard examples, reducing bias |
| Diverse algorithms available | **Voting** | Different algorithms have different blind spots |
| Need interpretability | None (ensemble = black box) | Use single Decision Tree instead |
| Fast prediction required | **Bagging (fewer trees)** or **Voting** | Boosting is sequential at training time but fast at prediction |

---

## 5. Week 6 Exercises (Exercise 5)

### Task 5.1 — HPO on Sonar Dataset

**Setup:** From Exercise 4, you have kNN + Split Validation on the Sonar dataset (208 rows, 60 features, seed 1992, stratified 60/40).

**Task:** Use Grid Search or Random Search in RapidMiner's Optimize Parameters operator to find the best k for kNN.

**Expected result:** Best k is likely 5–15 (Sonar has 60 noisy features, so more neighbours helps smooth out noise). Exercise 4 Task 1b gave 74.70% with k=4 — HPO should find a better value.

**RapidMiner setup:**
- Wrap Split Validation inside **Optimize Parameters (Grid)** or **Optimize Parameters (Random)**
- Set the hyperparameter to tune: `k` in the kNN operator
- Set search range: e.g. k ∈ {1, 2, 3, 5, 7, 10, 15, 20}
- Optimization criterion: accuracy (or another performance measure from the Performance operator)

### Task 5.2 — Ensemble on Iris

**Setup:** Iris dataset (150 rows, 4 features, 3 classes), Split Validation stratified 60/40.

**Task:** Compare single Decision Tree vs Bagging (multiple Decision Trees).

**Expected result:** Bagging should match or improve single-tree accuracy, with lower variance across different seeds.

---

## 6. Part V in the Bigger Picture

```
Part II: Classification algorithms (kNN, DT, NB)
    ↓
Part III: Evaluation (accuracy, confusion matrix, precision/recall)
    ↓
Part IV: Validation (overfitting, holdout, CV, bootstrap)
    ↓
Part V (this week): Improving models AFTER choosing them
    ├── HPO: tune the hyperparameters of the chosen model
    └── Ensembles: combine multiple models for better predictions
    ↓
Part VI (next week): Probability (Naive Bayes, Bayesian thinking)
```

HPO and Ensembles are both answers to the same question: "I have a decent model — how do I squeeze more performance out of it?" HPO finds better settings; Ensembles combine multiple models.

---

## Key Terms Summary

| Term | Definition |
|------|-----------|
| Hyperparameter | Setting configured before training; not learned from data |
| Grid Search | Test all combinations of hyperparameter values |
| Random Search | Test randomly sampled combinations; faster than Grid Search |
| Ensemble | Combining multiple classifiers to improve predictions |
| Voting | Each classifier votes; majority wins; classifiers independent |
| Bootstrapping | Sample with replacement; each sample ≈ 63% unique rows |
| Bagging | Bootstrapping + Aggregation; reduces overfitting via variance reduction |
| Boosting | Sequential training; misclassified examples weighted higher each round |
| Random Forest | Bagging + Decision Trees + random feature subsets per split |
| AdaBoost | Classic Boosting algorithm (Adaptive Boosting) |

---

## Connections to Other Courses

- **Python for Data Science:** `sklearn.model_selection.GridSearchCV`, `sklearn.ensemble.RandomForestClassifier`, `sklearn.ensemble.AdaBoostClassifier` implement exactly these concepts
- **Statistical Computing:** Bootstrapping appears again in Week 5 (confidence intervals via resampling) — same concept, different purpose
- **Mathematical Models:** The variance reduction in Bagging has a formal proof: Var(avg of B independent variables) = σ²/B; correlated classifiers don't reduce variance as much, hence the need for diversity
- **Week 4 (DSP):** Bootstrap Validation from Exercise 3 is the same sampling technique Bagging uses — reused here for ensemble construction, not just evaluation
