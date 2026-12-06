# Data Science Platform — Week 9 Lecture Notes
## Information Retrieval & Refined Evaluation

**BHT Berlin | WS 2026/27 | Nov 30, 2026 | Prof. Dr. P. Erdelt**

---

## Part VIII: Tool — Information Retrieval

Information Retrieval is the problem of finding relevant documents from a collection given a query. The core challenge: computers don't understand words — we need to turn text into numbers.

---

## 1. The Text Vectorization Pipeline

To use text in a ML model, every document becomes a vector of numbers.

**Pipeline steps:**

1. **Tokenise** — split text into individual words/tokens
2. **Normalise** — lowercase, remove punctuation
3. **Remove stop words** *(optional)* — drop common words: "the", "a", "is"
4. **Stem / lemmatise** *(optional)* — reduce to root form: "running" → "run"
5. **Build Bag of Words** — count how often each vocabulary term appears per document
6. **Apply TF-IDF weighting** — re-scale raw counts to reflect true information value

---

## 2. Bag of Words

After tokenisation, build a **vocabulary** from all unique terms across all documents.
Each document becomes a vector of term counts.

| | the | car | house | key |
|--|-----|-----|-------|-----|
| D1: "The car" | 1 | 1 | 0 | 0 |
| D2: "The house" | 1 | 0 | 1 | 0 |
| D3: "The car house" | 1 | 1 | 1 | 0 |
| D4: "The car house key" | 1 | 1 | 1 | 1 |

**Problem:** "the" appears everywhere but means nothing. Raw counts are noisy and length-sensitive.

---

## 3. Term Frequency (TF)

Normalise counts by document length:

> **TF(t, d) = count(t in d) / total terms in d**

This removes the length bias — a word that appears once in a 2-word doc is more "focused" on that term than once in a 1000-word doc.

---

## 4. Inverse Document Frequency (IDF)

Penalise terms that appear everywhere (they carry little distinctive meaning):

> **IDF(t) = ln(N / Nt)**

Where:
- N = total number of documents
- Nt = number of documents containing term t
- ln = natural logarithm (this course uses ln)

**Key properties:**
- If t appears in ALL documents: IDF = ln(N/N) = ln(1) = 0 → term is zeroed out
- If t appears in just 1 document: IDF = ln(N/1) = ln(N) → maximum weight

---

## 5. TF-IDF

Combine TF and IDF:

> **TF-IDF(t, d) = TF(t, d) × IDF(t)**

Result: a weight that is **high** for a term that is frequent in a specific document AND rare across the corpus. Terms like "the" get zero weight; unique terms like "key" get high weight.

---

## 6. Worked Example: Exercise 8 Task 1

**Corpus of 4 documents:**
- D1: "The car" (2 terms)
- D2: "The house" (2 terms)
- D3: "The car house" (3 terms)
- D4: "The car house key" (4 terms)

**Vocabulary: {the, car, house, key}**

### Step 1: TF table

| | the | car | house | key |
|--|-----|-----|-------|-----|
| D1 | 1/2 = 0.500 | 1/2 = 0.500 | 0 | 0 |
| D2 | 1/2 = 0.500 | 0 | 1/2 = 0.500 | 0 |
| D3 | 1/3 ≈ 0.333 | 1/3 ≈ 0.333 | 1/3 ≈ 0.333 | 0 |
| D4 | 1/4 = 0.250 | 1/4 = 0.250 | 1/4 = 0.250 | 1/4 = 0.250 |

### Step 2: IDF values (N = 4)

| Term | Nt (docs containing it) | IDF = ln(4/Nt) |
|------|------------------------|----------------|
| the | 4 | ln(4/4) = ln(1) = **0** |
| car | 3 | ln(4/3) ≈ **0.288** |
| house | 3 | ln(4/3) ≈ **0.288** |
| key | 1 | ln(4/1) = ln(4) ≈ **1.386** |

### Step 3: TF-IDF = TF × IDF

| | the (×0) | car (×0.288) | house (×0.288) | key (×1.386) |
|--|---------|-------------|---------------|-------------|
| D1 | 0 | 0.500×0.288 = **0.144** | 0 | 0 |
| D2 | 0 | 0 | 0.500×0.288 = **0.144** | 0 |
| D3 | 0 | 0.333×0.288 = **0.096** | 0.333×0.288 = **0.096** | 0 |
| D4 | 0 | 0.250×0.288 = **0.072** | 0.250×0.288 = **0.072** | 0.250×1.386 = **0.347** |

**Observations:**
- "the" → all zeros (stop word effect — appears in every doc → IDF = 0)
- "key" → highest weight in D4 (unique to that doc → high IDF)
- D1 and D2 are "most focused" on their unique term (higher TF for smaller docs)

---

## 7. Using TF-IDF for Similarity

Once documents are vectors, compute cosine similarity between query and documents:

> **similarity(q, d) = (q · d) / (|q| × |d|)**

The document with highest similarity is the most relevant result.

**Fraud example:** At eBay, tf-idf vectorisation of seller listing titles + cosine similarity can detect near-duplicate counterfeit listings — a fake "Rolex" listing might show very high similarity to known IP-violation listings in the past.

---

## 8. Refined Evaluation — Confusion Matrix

Before ROC curves, recall the confusion matrix:

|  | Predicted Positive | Predicted Negative |
|--|---------------------|---------------------|
| **Actually Positive** | TP (true positive) | FN (false negative) |
| **Actually Negative** | FP (false positive) | TN (true negative) |

**In Information Retrieval terminology:**
- **Retrieved AND Relevant** = TP
- **Retrieved but NOT Relevant** = FP (false alarm) → **Error Type I**
- **Not retrieved but IS Relevant** = FN (miss) → **Error Type II**
- **Not retrieved AND Not relevant** = TN

---

## 9. Evaluation Metrics

| Metric | Formula | Question it answers |
|--------|---------|---------------------|
| **Precision** | TP / (TP + FP) | Of what I retrieved, how much was relevant? |
| **Recall / Sensitivity / TPR** | TP / (TP + FN) | Of all relevant, how much did I find? |
| **Specificity** | TN / (TN + FP) | Of all negatives, how many did I correctly reject? |
| **Fall-out / FPR** | FP / (FP + TN) | Of all negatives, how many did I incorrectly flag? |

Note: **FPR = 1 − Specificity**

**The precision-recall tradeoff:**
- Lowering the classification threshold → more items retrieved → higher Recall, lower Precision
- Raising the threshold → fewer items retrieved → lower Recall, higher Precision

**Fraud analogy:** A fraud review queue — if you lower the fraud score threshold to catch more fraudsters (high Recall), you also flag more legitimate sellers (low Precision), wasting analyst time.

---

## 10. ROC Curve

The **Receiver Operating Characteristic** curve visualises classifier performance across all possible thresholds.

**Axes:**
- X-axis: **FPR (Fall-out)** = FP / (FP + TN) — false alarm rate
- Y-axis: **TPR (Recall/Sensitivity)** = TP / (TP + FN) — detection rate

**Construction:** vary the classification threshold from 0 to 1, plotting (FPR, TPR) at each step.

**Key reference points:**
- **(0, 0)** — threshold = 1: predict everything as negative → no detections, no false alarms
- **(1, 1)** — threshold = 0: predict everything as positive → detect everything, but all negatives flagged too
- **(0, 1)** — top-left corner = **perfect classifier**: all positives detected, zero false alarms
- **Diagonal** (y = x) = **random classifier**: flip a coin — your detection rate equals your false alarm rate

**AUC (Area Under the Curve):**

| AUC | Interpretation |
|-----|----------------|
| 1.0 | Perfect classifier |
| 0.5 | No better than random guessing |
| < 0.5 | Worse than random (flip your predictions!) |
| ≈ 0.7–0.8 | Good classifier |
| ≈ 0.9+ | Excellent classifier |

---

## 11. Lift and Lift Chart

**Motivation:** A model that correctly identifies 60% of fraud cases sounds good — but if 60% of your data is fraud anyway, the model added no value. Lift measures improvement over the baseline.

**Lift definition:**

> **Lift = (TP rate in top-N%) / (overall positive rate in full dataset)**

**Procedure for Lift Chart:**
1. Score all test instances with your model
2. Sort by predicted score, descending
3. Work through groups of 10% at a time
4. Count what % of that group is truly positive
5. Divide by the baseline (overall positive rate)

**Example:**
- Dataset: 1000 cases, 100 fraudulent (10% baseline)
- Top 10% (100 cases) by model score: 60 are actual fraud
- Lift at 10% = 60% / 10% = **6.0**  → model is 6× better than random in top decile

**Cumulative Lift Chart:** x-axis = % of data ranked by model score, y-axis = cumulative lift.
- At 100% data: lift = 1.0 (using all data = same as baseline)
- Steep initial rise = model concentrates positives at top

**Lift chart in RapidMiner:** use the "Lift" operator after Performance, or use the ROC/Lift Chart operator in the Validation process.

---

## 12. Summary: When to Use Each Metric

| Metric | Use when... |
|--------|-------------|
| Accuracy | Classes are balanced |
| Precision | False positives are costly (spam filter — annoying to block legit email) |
| Recall | False negatives are costly (fraud detection — missing fraud is costly) |
| F1 | Need a balance of Precision and Recall |
| AUC-ROC | Comparing classifiers, threshold-independent |
| Lift | Operational decisions — "top N% of my queue" |

**Fraud context:** eBay risk team uses Lift charts constantly — if you're going to review the top 10% of sellers flagged by the model, Lift tells you how much better that is than random sampling. A lift of 5× means your analyst time is 5× more efficient.

---

## Key Formulas Summary

| Formula | What it's for |
|---------|---------------|
| TF(t,d) = count(t,d) / total terms in d | Term frequency |
| IDF(t) = ln(N / Nt) | Inverse document frequency |
| TF-IDF(t,d) = TF × IDF | Information value of a term in a document |
| Precision = TP / (TP + FP) | Quality of retrievals |
| Recall = TPR = TP / (TP + FN) | Coverage of positives |
| FPR = FP / (FP + TN) | False alarm rate (ROC x-axis) |
| Lift = (% positives in top-N) / (overall % positive) | Improvement over random |

---

## Exercise 8 Summary (what you need to do)

**Task 1 — Text Vectorisation:**
1. Build the TF table for the 4-document corpus
2. Compute IDF for each term using ln(N/Nt)
3. Compute TF-IDF = TF × IDF
4. Observe: "the" → 0 everywhere; "key" → highest weight only in D4

**Task 2 — Lift Chart in RapidMiner:**
1. Load the LIFT CHART template
2. Run the process to generate a lift chart
3. Answer questions a–j about the lift chart output
4. Connect to ROC curve: a model with high AUC should also show high lift in early deciles
