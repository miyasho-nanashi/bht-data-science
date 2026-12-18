# Python for Data Science — Week 11 Lecture Notes
**Course:** Python for Data Science  
**Lecturer:** Felix Biessmann  
**Date:** Wednesday, December 16, 2026  
**Topic:** Machine Learning 2 — Feature Extraction, Model Evaluation, Pipelines

---

## 1. Overview

| Topic | What it covers |
|---|---|
| Feature Extraction | Turning raw data into vectors ML models can use |
| Scikit-Learn API | Transformers, Estimators, Pipelines |
| Model Evaluation | Accuracy, Precision, Recall, F1, cross-validation |

---

## 2. Feature Extraction

Feature extraction = transforming raw data into numeric vectors (the input to any ML model).

> **Key principle:** Extracting good features is **more important** than choosing the right ML model.

Feature extractors also have to be **optimised** along with model parameters — they are part of the pipeline, not just preprocessing.

### 2.1 Continuous Features

Continuous features (numbers like age, price, weight) often need **normalisation** before training:
- Needed for SGD-based models (keeps gradient steps balanced)
- Needed when regularising (penalises large weights fairly across features)

**Standard scaling (z-scoring)**

$$x \leftarrow \frac{x - \mu_x}{\sigma_x}$$

Result: mean = 0, std = 1

```python
from sklearn.preprocessing import StandardScaler

data = [[0, 0], [0, 0], [1, 1], [1, 1]]
scaler = StandardScaler()
scaler.fit(data)
print(scaler.mean_)              # [0.5, 0.5]
scaler.transform([[.5, .5]])     # [[0., 0.]]
```

**Min-max scaling**

$$x \leftarrow \frac{x - \min_x}{\max_x - \min_x}$$

Result: all values in range [0, 1]

```python
from sklearn.preprocessing import MinMaxScaler
```

### 2.2 Categorical Features

Categorical features have no numeric ordering (colours, user IDs, movie IDs).

**One-hot encoding**: each category becomes a binary column

```
red   → [1, 0, 0]
green → [0, 1, 0]
blue  → [0, 0, 1]
```

```python
from sklearn.preprocessing import OneHotEncoder

enc = OneHotEncoder()
X = [['red'], ['green'], ['blue'], ['red']]
enc.fit(X)
enc.transform([['red'], ['green'], ['blue']]).toarray()
# array([[0., 0., 1.],   # alphabetical: blue=0, green=1, red=2
#        [0., 1., 0.],
#        [1., 0., 0.]])
```

**Problems with one-hot encoding:**
- Cardinality must be known upfront — new categories can't be represented
- Similarity is lost (light-blue and blue are as different as black and white)

### 2.3 Text Features

#### Bag-of-Words (BoW)

Count word occurrences in a document:

| if | can | like | you | … |
|---|---|---|---|---|
| 1 | 1 | 1 | 2 | … |

- Loses word order and language structure
- Very sparse (most words = 0 for any given text)
- Very efficient

```python
from sklearn.feature_extraction.text import CountVectorizer

corpus = [
    'This is the first document.',
    'This document is the second document.',
    'And this is the third one.',
    'Is this the first document?'
]
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(corpus)
print(vectorizer.get_feature_names_out())
# ['and' 'document' 'first' 'is' 'one' 'second' 'the' 'third' 'this']
X.toarray()
```

#### N-Grams

Count sequences of n words to capture some word order:

| if you | you like | … |
|---|---|---|
| 1 | 1 | … |

**Memory cost** (vocabulary size V):
- unigrams: V
- bigrams: V²
- trigrams: V³

#### Character N-Grams

Use characters instead of words as tokens — powerful for language-independent models and spelling correction.

```python
vect = CountVectorizer(analyzer='char', ngram_range=(1,3)).fit(animals)
```

**Spelling correction via character n-gram similarity:**

```python
# String similarity = matrix-vector multiplication
typo = 'olifant'
string_similarity = correct_spelling @ vect.transform([typo]).T.toarray()
animals[string_similarity.argmax()]   # 'Elefant'
```

#### TF-IDF (Term Frequency / Inverse Document Frequency)

Frequent words like "the" appear everywhere but carry no meaning. TF-IDF downweights them:

$$\text{idf}(t, D) = \log \frac{|\text{number of documents}|}{|\text{documents containing } t|}$$

Alternative: **stopwords** — just exclude common meaningless words.

### 2.4 Image Features

**Classical: HOG (Histograms of Oriented Gradients)**
- Captures shape via edge direction histograms
- Fast but outperformed by neural networks

```python
from skimage.feature import hog
fd, hog_image = hog(image, orientations=8, pixels_per_cell=(16, 16),
                    cells_per_block=(1, 1), visualize=True, channel_axis=-1)
```

**Modern: CNN features (pretrained)**
- State-of-the-art for most vision tasks
- Train from scratch requires huge compute — use **pretrained models** as feature extractors

```python
import torch
from torchvision import models
model = models.resnet50(pretrained=True)
model = torch.nn.Sequential(*list(model.children())[:-2])  # remove final layers
model.eval()
with torch.no_grad():
    features = model(input_tensor)   # shape: (2048, H, W)
```

> Fraud/risk: CNN features from a pretrained ResNet were used at eBay to detect counterfeit product images — the last layer removed, penultimate layer used as a 2048-dim feature vector, then logistic regression trained on top.

---

## 3. Scikit-Learn API

### 3.1 Two types of objects

| Type | Has data-dependent state? | Key method |
|---|---|---|
| **Transformer** | No | `transform(X)` |
| **Estimator** | Yes (learns from data) | `fit(X, y)` → then becomes a Transformer |

An Estimator **does nothing useful until you call `fit()`**.

Examples:
- `CountVectorizer.fit()` → learns vocabulary
- `Perceptron.fit()` → learns weight vector
- `StandardScaler.fit()` → learns mean and std

### 3.2 Pipelines

Chain feature extraction + model into one object:

```python
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import Perceptron

text_clf = Pipeline([
    ('vect', CountVectorizer()),
    ('clf', Perceptron())
])

text_clf.fit(reviews, sentiment)
text_clf.predict(["this is a great movie"])
```

**Pipeline benefits:**
- One `fit()` call trains everything end-to-end
- One `predict()` call runs the whole chain
- All hyperparameters can be optimised jointly (e.g. with `GridSearchCV`)
- Prevents data leakage (fit only on training data, transform test data)

### 3.3 ColumnTransformer — mixed feature types

Real datasets have mixed types (numeric + categorical). `ColumnTransformer` handles each column type separately and concatenates the results:

```python
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression

# Numeric pipeline: impute missing → scale
numeric_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler())
])

# Categorical pipeline: impute missing → one-hot encode
categorical_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='constant', fill_value='missing')),
    ('onehot', OneHotEncoder(handle_unknown='ignore'))
])

preprocessor = ColumnTransformer(transformers=[
    ('num', numeric_transformer, ['age', 'fare']),
    ('cat', categorical_transformer, ['embarked', 'sex', 'pclass'])
])

clf = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', LogisticRegression())
])

X_train, X_test, y_train, y_test = train_test_split(X_df, y_series, test_size=0.2)
clf.fit(X_train, y_train)
clf.score(X_test, y_test)   # 0.790 on Titanic dataset
```

---

## 4. Model Evaluation

> **Key rule:** Because ML models can memorise any training dataset, **all metrics must be computed using cross-validation** (held-out test data, never training data).

### 4.1 Accuracy

$$\text{accuracy} = \frac{\text{correct predictions}}{\text{total data points}}$$

```python
from sklearn.metrics import accuracy_score
y_true = [1, 0, 1, 1]
y_pred = [1, 1, 1, 1]
accuracy_score(y_true, y_pred)   # 0.75
```

**Problem:** Useless with imbalanced classes. If 99% are class 0, predicting 0 always gives 99% accuracy.

### 4.2 Precision

Of all the instances the model **predicted positive**, how many were actually positive?

$$\text{precision} = \frac{|\text{relevant} \cap \text{predicted}|}{|\text{predicted}|}$$

```python
from sklearn.metrics import precision_score
y_true = [1, 0, 1, 1]
y_pred = [1, 1, 0, 0]
precision_score(y_true, y_pred)   # 0.5
```

> Fraud/risk: precision = of all sellers I flagged as fraudulent, how many actually were? Low precision → too many false positives → harming legitimate sellers.

### 4.3 Recall

Of all the instances that **actually were positive**, how many did the model find?

$$\text{recall} = \frac{|\text{relevant} \cap \text{predicted}|}{|\text{relevant}|}$$

```python
recall_score(y_true, y_pred)   # 0.333
```

> Fraud/risk: recall = of all actual fraudsters, how many did I catch? Low recall → missing fraud → financial loss.

### 4.4 F1 Score

Harmonic mean of precision and recall — balances both:

$$F_1 = 2 \cdot \frac{\text{precision} \cdot \text{recall}}{\text{precision} + \text{recall}}$$

```python
from sklearn.metrics import f1_score
f1_score(y_true, y_pred)   # 0.4
```

### 4.5 Precision vs Recall trade-off

| Scenario | Prioritise | Why |
|---|---|---|
| Fraud detection (miss fraud = costly) | **Recall** | Don't miss fraudsters |
| Account suspension (false positive = costly) | **Precision** | Don't wrongly ban users |
| Balanced | **F1** | Both matter equally |

### 4.6 Multiclass precision

Binary precision → need to average for multiple classes:
- **micro**: count TP/FP across all classes, then compute
- **macro**: compute per class, then average equally
- **weighted**: compute per class, weight by class frequency

```python
precision_score(y_true, y_pred, average='micro')
precision_score(y_true, y_pred, average='macro')
precision_score(y_true, y_pred, average='weighted')
```

### 4.7 Classification report

```python
from sklearn.metrics import classification_report
print(classification_report(y_pred, y_true))
```

---

## 5. Key Concepts Summary

| Concept | One-line definition |
|---|---|
| Feature extraction | Transform raw data → numeric vectors |
| z-scoring | x ← (x − μ) / σ — zero mean, unit variance |
| Min-max scaling | x ← (x − min) / (max − min) — range [0,1] |
| One-hot encoding | Categorical → binary vector, one 1 per row |
| Bag-of-words | Word count histogram per document |
| n-gram | Sequence of n tokens; memory cost = Vⁿ |
| TF-IDF | Downweights frequent but uninformative words |
| Transformer | sklearn object that transforms data (no fit needed) |
| Estimator | sklearn object that learns from data (must fit first) |
| Pipeline | Chain of estimators — fit/predict in one call |
| ColumnTransformer | Apply different pipelines to different columns |
| Accuracy | Correct / total — fails on imbalanced data |
| Precision | TP / (TP + FP) — quality of positive predictions |
| Recall | TP / (TP + FN) — coverage of actual positives |
| F1 | Harmonic mean of precision and recall |
| Cross-validation | Always evaluate on held-out data, never training data |

---

## 6. Review Quiz

**Q1.** What is more important: choosing the right ML model or choosing good features?
<details>
<summary>Answer</summary>

According to the lecture: **choosing good features is more important** than choosing the right ML model. Feature extractors must also be optimised as part of the pipeline, not treated as fixed preprocessing.

</details>

**Q2.** You have a feature "city" with 500 possible values. What's the problem with one-hot encoding it?
<details>
<summary>Answer</summary>

It creates 500 binary columns — a very high-dimensional, sparse representation. Also: new cities not seen at training time can't be represented. And similarity is lost (nearby cities are as "different" as cities on opposite sides of the world).

</details>

**Q3.** What does `StandardScaler.fit()` actually learn?
<details>
<summary>Answer</summary>

It computes and stores the **mean (μ)** and **standard deviation (σ)** of the training data. `transform()` then applies `x ← (x − μ) / σ`.

</details>

**Q4.** What is the difference between a Transformer and an Estimator in sklearn?
<details>
<summary>Answer</summary>

A **Transformer** does not have data-dependent state — it can `transform()` immediately. An **Estimator** learns from data and must be `fit()` first; once fitted it also becomes a Transformer.

</details>

**Q5.** Why must you always use cross-validation when evaluating an ML model?
<details>
<summary>Answer</summary>

Because ML models can memorise any training dataset. A model could report 100% accuracy on training data by simply memorising it — this tells you nothing about generalisation. Held-out test data gives an honest estimate of performance on unseen examples.

</details>

**Q6.** A fraud detection model has precision=0.95 and recall=0.30. What does this mean operationally?
<details>
<summary>Answer</summary>

When it flags something as fraud, it's right 95% of the time (almost no false positives — good for avoiding wrongful bans). But it only catches 30% of actual fraud (misses 70% — very costly in financial losses). You'd want to lower the decision threshold to increase recall, accepting some drop in precision.

</details>
