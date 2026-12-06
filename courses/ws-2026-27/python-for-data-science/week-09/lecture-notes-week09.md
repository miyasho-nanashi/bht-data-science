# Python for Data Science — Week 9 Lecture Notes
**Course:** Python for Data Science  
**Lecturer:** Felix Biessmann  
**Date:** Wednesday, December 2, 2026  
**Topic:** Machine Learning 1 — Introduction and Simple Supervised Learning

---

## 1. What is Machine Learning?

**Definition:** Given a model class f(·) and some data x, Machine Learning learns a function f(x) that takes data as input and makes a prediction.

ML systems:
- **Learn rules from data** (as opposed to handcrafted rules)
- **Perform cognitive tasks** (emulating human cognition)

The key shift: instead of a human writing rules, the machine discovers them from examples.

```
Data + Labels → Training → Model f(x) → Predictions
```

---

## 2. A Short History of Machine Learning

| Year | Event |
|---|---|
| 1632 | Bodies as biological machines [Descartes] |
| 1940/50 | **Cybernetics — mechanics of cognition** [Wiener, 1948] |
| 1950 | Turing Test — "Can machines think?" [Turing] |
| 1958 | Perceptron — first artificial neural network [Rosenblatt] |
| 1966 | ELIZA — early chatbot [Weizenbaum] |
| 1973 | AI winter — rule-based AI hits scalability wall [Lighthill] |
| 1980 | Chinese Room argument — against machine intelligence [Searle] |
| 2010+ | New AI — machines learn rules from data [Russell & Norvig] |

**Key inflection point:** The 1973 AI winter happened because classical AI (hand-made rules) had no scalability and no unified theory of cognition. The solution was to let machines learn rules from data instead.

---

## 3. What ML is Not

ML is **not**:
- Algorithms that do not learn from data
- Expert systems with handcrafted logic/rules

### Rule-based spam classifier (old AI):

```python
def classify_mail(text):
    spam_score = 0
    if 'Viagra' in text:
        spam_score += 1
    if 'money' not in text:
        spam_score -= 1
    return spam_score > 0
```

**Problems with rule-based systems:**
- Require human experts to write and maintain rules
- Rules go stale as patterns change
- Don't scale — thousands of rules become unmanageable
- Don't generalise to new patterns

### ML spam classifier (new AI):

```python
def predict_spam(word_histogram={'Viagra': 1, ...}):
    rules = {'Viagra': 10.0, 'Homework': -1.0, ...}  # learned from data
    spam_score = sum(word_histogram[w] * rules[w] for w in rules)
    return spam_score > 0
```

The rules are **learned** from labelled examples, not written by hand.

> Fraud/risk parallel: eBay's early fraud detection used manual rule lists ("flag if price < 20% of market"). These don't scale — there are too many fraud patterns. ML learns them automatically from historical fraud cases.

---

## 4. Rules and Data as Vectors

ML rules can be expressed as **vector/matrix operations**. This is what makes them mathematically tractable and optimisable.

- A data point = a **vector** (array of feature values)
- A dataset = a **matrix** (rows = examples, columns = features)
- Learned rules = a **weight vector**
- Prediction = **inner product** of data vector and weight vector: `score = x · w`

### Spam as a vector operation

Word counts for an email → feature vector x  
Learned word weights → weight vector w  
Spam score → x · w (dot product)

This is the foundation of **linear classifiers**.

---

## 5. Training ML Models

Standard training procedure:

1. Pick a **model** (Neural Network, Linear Regression, SVM, …)
2. Pick a **loss function** — measures prediction error (e.g. mean squared error)
3. Pick a **regularizer** — controls model complexity, prevents overfitting
4. Pick an **optimizer** — usually gradient descent
5. **Minimise** loss + regularizer on training data
6. **Evaluate** on independent test data

### Objective function

$$e(w) = l(x, w) + r(w)$$

- $l(x, w)$ = **loss** — how bad are the predictions? e.g. $||y - \hat{y}||_2^2$
- $r(w)$ = **regularizer** — how complex is the model? e.g. $||w||_2^2$ (penalises large weights)

---

## 6. Gradient Descent

Objective functions are minimised by **gradient descent**:

$$w_{t+1} \leftarrow w_t - \eta \nabla e(w)$$

- $w$ = parameters to optimise (weights)
- $t$ = iteration
- $\eta$ = **learning rate** (step size)
- $\nabla e(w)$ = gradient — direction of steepest increase

**Intuition:** Stand on a hilly landscape. At each step, look which direction is steepest downhill and take a step that way. Repeat until you reach the bottom (minimum).

### Key derivatives to know

| Function $f(x)$ | Derivative $f'(x)$ |
|---|---|
| $x^n$ | $nx^{n-1}$ |
| $\mathbf{x}^\top \mathbf{w}$ | $\mathbf{w}$ |
| $\mathbf{x}^\top \mathbf{x}$ | $2\mathbf{x}$ |

### Stochastic Gradient Descent (SGD)

Standard gradient descent computes the gradient over **all** data — expensive for large datasets.

**SGD** estimates the gradient from a **single data point** (or small mini-batch):
- Much faster per update
- Noisier, but converges well in practice

**SGD failure modes:**
- Learning rate $\eta$ **too small** → converges very slowly
- Learning rate $\eta$ **too large** → overshoots the minimum, oscillates
- **High feature variance** (e.g. one feature 0–10,000, another 0–1) → SGD thrashes on the high-variance dimension

**Fix:** Standardise features to mean=0, std=1 before training.

---

## 7. Types of ML Models

### Unsupervised Learning
- Learns to reconstruct data, finds patterns
- Does **not** require labels
- Examples: PCA, Autoencoders, Clustering (k-means)

### Supervised Learning
- Learns to predict a target variable from labelled examples
- **Regression** (continuous target): Linear Regression, Kernel Regression, Neural Networks
- **Classification** (categorical target): Logistic Regression, SVM, Neural Networks, Perceptron

---

## 8. Linear Classification

A linear classifier draws a **hyperplane** (line in 2D, plane in 3D, D-1 dimensional subspace in D dimensions) to separate two classes.

**Key facts:**

- If two classes **cannot** be separated by a line, a **feature transformation** might make them separable — this is the foundation of the kernel trick
- A **combination** of linear classifiers (e.g. a neural network) **can** create non-linear boundaries even if no single line works
- With enough parameters, a model can memorise any training dataset — but this means **overfitting**, not generalisation

> Fraud/risk: raw price ratio alone doesn't separate fraudulent from legit sellers — but combining price ratio, account age, and listing velocity (a feature transformation) often does.

---

## 9. Challenges of ML

| Challenge | Description |
|---|---|
| Data dependency | Behaviour changes with data quality — can't test like normal software |
| Overfitting | Model memorises training data, fails on new data |
| Hyperparameters | Model selection (which architecture?) can't be directly optimised |
| Label scarcity | Supervised learning requires labelled examples |
| Interpretability | Hard to explain why a model made a decision |

---

## 10. The Perceptron

**Frank Rosenblatt** (American psychologist) invented the Perceptron in 1958 — the first neural network. Implemented in hardware.

The Perceptron is a **binary linear classifier**:
- Prediction: `sign(x · w)` → +1 or -1
- Update rule: when a point is misclassified, adjust w toward the correct side

### Perceptron training algorithm

```python
def perceptron_train(X, Y, iterations=100, eta=0.1):
    weights = np.random.randn(X.shape[1]) * 1e-5   # small random init

    for it in range(iterations):
        # find misclassified points
        wrong = (np.sign(X @ weights) != Y).nonzero()[0]
        if len(wrong) > 0:
            # pick one misclassified point at random
            rand_ex = np.random.choice(wrong)
            # update: move weights toward correct classification
            weights += eta * Y[rand_ex] * X[rand_ex]

    return weights
```

**Key idea:** `X @ weights` is the matrix-vector dot product — prediction for all samples at once. `np.sign()` converts score to ±1.

**Limitation:** The Perceptron only converges if the data is **linearly separable**. For non-separable data, use logistic regression or neural networks.

### Application: Handwritten digit recognition (MNIST)

- 10 classes (digits 0–9), 16×16 pixel images
- Train one **binary** perceptron per digit: "is this a 5 or not?"
- Repeat for all 10 digits → 10 perceptrons → pick the most confident

---

## 11. Key Concepts Summary

| Concept | One-line definition |
|---|---|
| Machine Learning | Learning f(x) from data instead of hand-coding rules |
| Loss function | Measures prediction error: $\|y - \hat{y}\|^2$ |
| Regularizer | Penalises complexity: $\|w\|^2$ |
| Gradient descent | Iterative minimisation: $w \leftarrow w - \eta \nabla e(w)$ |
| SGD | Gradient estimated from one point, not all data |
| Learning rate $\eta$ | Step size — too small: slow; too large: oscillates |
| Perceptron | Simplest linear classifier; update on misclassified points |
| Overfitting | Memorising training data; fails on new data |
| Feature transformation | Map data to new space where it becomes linearly separable |

---

## 12. Review Quiz

**Q1.** The lecture lists "Cybernetics" in the history of ML. What phrase does it use to describe cybernetics?
<details>
<summary>Answer</summary>

"Cybernetics — **mechanics of cognition**" [Wiener, 1948]. The lecture frames cybernetics as an early attempt to mechanise/model cognitive processes.

</details>

**Q2.** According to Searle's Chinese Room argument, is a machine that correctly translates Chinese intelligent?
<details>
<summary>Answer</summary>

No. Searle argues that correctly manipulating symbols (producing correct Chinese output) does not imply understanding or intelligence. Syntax is not sufficient for semantics. The machine produces correct output by following rules, not by understanding.

</details>

**Q3.** What is the difference between full-batch gradient descent and SGD?
<details>
<summary>Answer</summary>

Full-batch GD computes the gradient over **all** data points per update — accurate but slow. SGD estimates the gradient from **one data point** (or mini-batch) — noisy but fast. SGD is what's used in practice for large datasets.

</details>

**Q4.** Two classes are not linearly separable. Can a combination of linear classifiers still separate them?
<details>
<summary>Answer</summary>

Yes. Neural networks are combinations of linear classifiers with activation functions and can create non-linear decision boundaries — even when no single hyperplane works.

</details>

**Q5.** Write the perceptron weight update rule in one line of Python, given a misclassified example index `i`, learning rate `eta`, data matrix `X`, and labels `Y`.
<details>
<summary>Answer</summary>

```python
weights += eta * Y[i] * X[i]
```

Move the weight vector toward the correct side by a step proportional to the learning rate and the true label.

</details>

**Q6.** Why is ML harder to test than normal rule-based software?
<details>
<summary>Answer</summary>

Rule-based software has deterministic logic you can unit test independently. ML model behaviour is defined by training data — the same code with different data produces a completely different model. Performance depends on data distribution, quality, and label noise. You need held-out test sets and cross-validation, not just unit tests.

</details>
