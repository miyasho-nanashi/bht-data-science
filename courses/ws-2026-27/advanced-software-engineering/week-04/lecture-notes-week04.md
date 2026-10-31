# ASE Week 4 — Natural Language Processing: Introduction
**Course:** Advanced Software Engineering  
**Date:** Oct 28, 2026 (Tuesday, Week 4)  
**Lecturers:** Dr. Harald Stein & Prof. Dr. Selcan Ipek-Ugay

---

## Key Concepts This Week

- What NLP is, why it's hard, its history from 1950s to Transformers
- **Text Preprocessing:** Tokenization (5 types), POS Tagging, Stemming vs Lemmatization, Named Entity Recognition (NER)
- **Text Representation Models:** Bag-of-Words, N-Grams, TF-IDF, One-Hot Encoding, Word2Vec (CBOW + Skip-Gram), FastText, Contextualized Embeddings (BERT)
- **Language Models:** Word frequency classification, Markov Chains, RNN (with vanishing gradient problem), LSTM (3 gates), Attention mechanisms before Transformers

---

## 1. What is NLP?

NLP bridges the gap between **human language** and **computer understanding**. It combines:
- Computer science + artificial intelligence + linguistics

**Goal:** Enable computers to understand, interpret, and *generate* human language in a meaningful way.

**Real-world applications:** voice assistants, chatbots, translation, sentiment analysis, customer service automation.

### NLP Task Types (big picture)

| Category | Techniques | Goal |
|---|---|---|
| Preprocessing | Tokenization, Stemming, POS, NER | Prepare text for algorithms |
| Classification | Sentiment analysis, text classification | Assign labels to text |
| Representation | TF-IDF, N-Grams, Word Embeddings | Convert text → numbers |
| Deep Learning | RNN/LSTM, Attention, BERT | Advanced pattern recognition |
| Generation | QA, summarization, translation | Create new text |

### Generic NLP Pipeline

```
Input text → Preprocessing (tokenize, clean) → Context Analysis (parse, semantics) → ML Model → Output (classification, generation, etc.)
```

### Historical Timeline

| Era | Key Development |
|---|---|
| 1950s–1960s | Georgetown-IBM experiment (Russian→English translation, 1954); Turing Test concept |
| 1980s–2010 | Statistical revolution: Hidden Markov Models, BoW, TF-IDF |
| 2010s | Deep learning: Word2Vec (2013), BERT (2018) |
| 2020s | GPT, Transformer architectures — state-of-the-art text generation |

---

## 2. Text Preprocessing

Before any ML model can process language, raw text must be cleaned and structured. The four core preprocessing techniques are:

### 2.1 Tokenization

**What it is:** Dividing text into smaller units (tokens) — words, characters, subwords, or sentences.

**Why it matters:** Converts unstructured text into a format ML models can work with.

**eBay fraud example:** Before classifying seller listings as "prohibited" or "allowed," you first tokenize each listing title so the classifier can work word-by-word.

#### 5 Tokenization Approaches

| Type | What it does | Example | Best for |
|---|---|---|---|
| **Character** | Split into individual chars | "Chat" → ["C","h","a","t"] | Morphologically rich languages, OCR |
| **Subword** | Split into meaningful subunits | "unusual" → ["un","usual"] | Out-of-vocabulary handling, LLMs |
| **Word** | Split on whitespace/punctuation | "The grass is green" → ["The","grass","is","green"] | English text (clear word boundaries) |
| **Phrase** | Group meaningful multi-word units | "New York" stays together | Named entities, compound nouns |
| **Sentence** | Split on sentence boundaries | Paragraph → list of sentences | Document-level analysis |

### 2.2 POS Tagging (Part-of-Speech)

**What it is:** Assigns grammatical categories (noun, verb, adjective…) to each word based on context.

**How it works:** After tokenization, context analysis resolves ambiguities. Algorithms used:
- Traditional: Hidden Markov Models (HMM), rule-based systems
- Modern: Transformer-based (BERT) — context-aware, much more accurate

**Example:** "eBay suspended the seller" → ["eBay"=NOUN, "suspended"=VERB, "the"=DET, "seller"=NOUN]

### 2.3 Stemming

**What it is:** Reducing words to their root form by chopping off suffixes/prefixes — no context awareness.

**Purpose:** Reduces vocabulary size, improves search relevance, groups related words.

**Challenges:** May produce non-words ("argue" → "argu"), can over-stem or under-stem.

| Original | Stemmed | What was removed |
|---|---|---|
| Running | Run | "-ing" |
| Studies | Studi | "-es" |
| Happily | Happi | "-ly" |
| Argument | Argu | "-ment" |
| Organization | Organ | "-ization" |

#### NLTK Stemmers in Python

| Stemmer | Characteristics | Use case |
|---|---|---|
| **Porter** | Widely used, heuristic suffix removal | Search engines, text classification |
| **Snowball** | Improved Porter, multilingual | Multilingual NLP, sentiment analysis |
| **Lancaster** | Faster, more aggressive (shorter stems) | High-speed preprocessing |
| **Regexp** | Custom regex rules | Domain-specific tasks |
| **ARLSTem** | Arabic language stemming | Arabic NLP |
| **RSLP** | Portuguese stemming | Portuguese NLP |

### 2.4 Lemmatization

**What it is:** Reducing words to their dictionary base form (lemma) using **context and POS** — produces real words.

**How it works:** tokenize → POS tag → morphological analysis → dictionary lookup → output lemma.

| Original | Lemmatized | POS | Why |
|---|---|---|---|
| Running | Run | Verb | base form of verb |
| Studies | Study | Noun | removes plural "-es" correctly |
| Happily | Happy | Adjective | adverb → base adjective |
| Better | Good | Adjective | irregular form — needs dictionary |

#### Stemming vs Lemmatization — Quick Comparison

| Aspect | Stemming | Lemmatization |
|---|---|---|
| Method | Heuristic, chop suffixes | Vocabulary + morphological analysis + POS |
| Output | May be non-words ("studi") | Always valid words ("study") |
| Context | Ignores context | Context-aware |
| Speed | **Faster** | Slower |
| Accuracy | Lower | **Higher** |
| Use when | Speed matters, rough grouping ok | Accuracy matters (translation, knowledge graphs) |

### 2.5 Named Entity Recognition (NER)

**What it is:** Identifies and classifies named entities — people, organizations, locations, dates, money — in text.

**Entity types:**
- `PERSON` — people's names
- `ORG` — organizations, companies
- `LOC` — locations, countries, cities
- `DATE` — dates and times
- `GPE` — geopolitical entities
- `MONEY` — monetary values
- Custom entity types also possible

**eBay fraud example:** NER on seller listings extracts entity types to flag suspicious patterns — if a listing mentions "Louis Vuitton" (ORG) but the seller has no brand authorization on record, it triggers an IP violation review. NER also extracts addresses from mass-registration accounts to detect shared shipping locations.

**Modern approach:** BERT-based NER — context-aware, far more accurate than rule-based.

---

## 3. Text Representation Models

To run ML models, text must become numbers. There are several approaches, from simple to sophisticated.

### Overview: Context-independent vs Context-dependent

```
Context-Independent ──────────────────────── Context-Dependent
BoW → N-Grams → TF-IDF → One-Hot → Word2Vec → FastText → BERT
(counts)     (sequences)  (weighted)   (binary)   (semantic)  (subword) (contextual)
```

### 3.1 Bag-of-Words (BoW)

**What it is:** Represent a document as a vector of word counts, ignoring grammar and word order.

**Example:**
```
Vocabulary: [cat, dog, mat, sat, the]
"The cat sat on the mat" → [1, 0, 1, 1, 2]
"The dog chased the cat" → [1, 1, 0, 0, 2]
```

**Limitations:**
- Ignores word order ("dog bites man" vs "man bites dog" are the same)
- No context or meaning captured
- High-dimensional sparse vectors for large vocabularies

**Use cases:** Document classification, spam detection, topic modeling, quick prototyping.

**eBay fraud example:** BoW on seller messages to detect spam — count occurrences of words like "urgent", "wire transfer", "off-platform" to flag fraudulent communication patterns.

### 3.2 N-Grams

**What it is:** Extends BoW by counting sequences of n consecutive words instead of individual words.

| N | Name | Example from "The cat sat" |
|---|---|---|
| 1 | Unigram | ["The", "cat", "sat"] |
| 2 | Bigram | ["The cat", "cat sat"] |
| 3 | Trigram | ["The cat sat"] |

**Advantage over BoW:** Captures some local word order and context ("not good" vs "good").

**Typical application:** Autocompletion (predict next word), spell checking, language modeling.

**eBay fraud example:** Bigrams in item titles — "replica watch" or "inspired by" are bigram signals for counterfeit goods, even if "replica" alone might appear in legitimate listings.

### 3.3 TF-IDF (Term Frequency–Inverse Document Frequency)

**What it is:** Measures how important a term is **within a specific document relative to the whole corpus**.

**Core idea:** A word that appears often in document A but rarely everywhere else is highly characteristic of A.

#### Formulas

```
TF(t, d)  = (count of term t in document d) / (total terms in document d)
IDF(t)    = log( total documents / documents containing t )
TF-IDF(t, d) = TF(t, d) × IDF(t)
```

#### Worked Example

Documents:
- D1: "The cat sat on the mat" (6 words)
- D2: "The dog chased the cat" (5 words)
- D3: "The cat and the dog played" (6 words)

**TF for "cat":**
- D1: 1/6 = 0.167, D2: 1/5 = 0.200, D3: 1/6 = 0.167

**IDF for "cat":** log(3/3) = log(1) = 0  ← appears in ALL docs, so it's useless for distinguishing

**IDF for "sat":** log(3/1) = log(3) = 1.099  ← only appears in D1, very distinctive

**Result:** "sat", "mat" score high in D1; "chased" scores high in D2; "played", "and" score high in D3. Common words ("the", "cat") get TF-IDF ≈ 0.

**eBay fraud example:** TF-IDF on item descriptions — a term like "OEM" appearing frequently in one seller's listings but rarely across the platform scores high. Combined with known counterfeit signals, this surfaces suspicious listings for review.

### 3.4 One-Hot Encoding

**What it is:** Each word in the vocabulary is a binary vector with a single 1 and all other positions 0.

```
Vocabulary: [cat, dog, mat, sat]
"cat" → [1, 0, 0, 0]
"dog" → [0, 1, 0, 0]
```

**Fatal limitation:** Cosine similarity between any two different words = 0. "cat" and "feline" are as different as "cat" and "spaceship". No semantic relationships captured at all.

**Why learn it:** Historical starting point — understanding its failure motivates Word2Vec.

### 3.5 Word2Vec

**What it is:** Shallow neural network that learns word embeddings — dense vectors in continuous space where semantically similar words cluster together.

**Famous example:** king − man + woman ≈ queen (vector arithmetic captures meaning)

**Key insight:** Words with similar meanings appear in similar contexts → train network to predict context → the learned weights become the word vectors.

#### Two Training Methods

**CBOW (Continuous Bag-of-Words):**
- Input: context words (surrounding words) → Output: predict the target word
- "The ___ sat on the mat" → predict "cat"
- Works well for frequent words; faster training

**Skip-Gram:**
- Input: target word → Output: predict the context words
- "cat" → predict ["The", "sat", "on", "the", "mat"]
- Better for rare words and capturing rich relationships
- More computationally intensive

| | CBOW | Skip-Gram |
|---|---|---|
| Direction | Context → Target | Target → Context |
| Strength | Frequent words, fast | Rare words, richer embeddings |
| Use when | Large datasets, speed | High accuracy, rare vocabulary |

#### Word2Vec Limitation
Cannot handle **out-of-vocabulary (OOV) words** — if "screentime" (compound) wasn't in training data, no embedding exists. Also **morphologically blind** — "run", "running", "runner" get completely separate embeddings with no shared information.

### 3.6 FastText

**What it is:** Word2Vec extension that represents words as **bags of character n-grams** (subword units).

**How it works:**
1. Break word into overlapping character n-grams: "where" → ["<wh", "whe", "her", "ere", "re>"]
2. Learn vector for each n-gram
3. Final word embedding = sum/average of its n-gram vectors

**Advantage over Word2Vec:**
- Handles OOV words — compose from known subwords
- Better for morphologically rich languages (German, Finnish, Turkish)
- Better for noisy text (typos, social media slang)

**eBay fraud example:** FastText handles seller-created misspellings in counterfeit listings ("Louiis Vuitton", "Gucc1") better than Word2Vec, which would have no embedding for the misspelled variant.

### 3.7 Cosine Similarity

Used to measure how similar two word/document vectors are, regardless of their magnitude.

```
cos(θ) = (A · B) / (|A| × |B|)
```

- cos = 1 → vectors point same direction → very similar
- cos = 0 → perpendicular → unrelated
- cos = -1 → opposite direction → opposite meaning

Used heavily in **semantic search** and **vector databases** (e.g., finding similar fraud patterns).

### 3.8 Contextualized Word Embeddings (BERT)

**What it is:** Unlike Word2Vec (one vector per word regardless of context), contextualized embeddings generate **different vectors for the same word depending on its sentence context**.

**Example:** "bank" in "river bank" vs "bank account" → completely different embeddings in BERT.

**BERT (Bidirectional Encoder Representations from Transformers):**
- Reads the full sentence bidirectionally (left→right AND right→left simultaneously)
- Attention mechanism determines which words are most relevant to each other
- Pre-trained on massive text corpora, fine-tuned on specific tasks

**Use cases:** Question answering, reading comprehension, sentiment analysis, NER.

---

## 4. Language Models

Language models predict the likelihood of word sequences — enabling text generation, classification, and understanding.

### 4.1 Word Frequency for Text Classification

**Simple approach:** Count how often specific words appear in documents from different categories. Use those counts as features for logistic regression or softmax.

**Example:** Plot words from a physics book vs biology book in 2D space. Words like "Electron", "Newton" cluster near physics; "Cell", "Mitochondria" cluster near biology. A classification boundary (logistic regression line) separates them.

**AWS fraud example:** Count frequency of "abuse", "spam", "violation", "scraping" in support tickets vs normal tickets. These frequency features alone give a simple but effective classifier for routing abuse reports.

### 4.2 Markov Chain Language Models

**What it is:** Predicts the next word based only on the previous n words (the **Markov Property** — future depends only on current state, not full history).

**Components:**
- **States:** Words or sequences of words
- **Transitions:** Probabilities of moving from one state to another
- **Order:** How many previous words are considered (bigram = 1, trigram = 2…)

**Example (bigram):**
```
P("cat" | "the") = count("the cat") / count("the")
```

**Limitation:** No semantic understanding, struggles with long-range dependencies. Works for short text prediction (autocomplete, simple chatbots).

### 4.3 Recurrent Neural Networks (RNN)

**What it is:** Neural network designed for sequential data. Each neuron is connected to itself — output from previous step becomes input to next step, creating a "memory" of earlier inputs.

**Strengths:**
- Designed for sequential data (text, time series)
- Captures order and context
- Relatively easy to train

**Fatal flaw: Vanishing Gradient Problem**
- During backpropagation, gradients get multiplied many times through the sequence
- They shrink exponentially → early inputs have nearly zero influence on learning
- The model effectively "forgets" what happened many steps ago

**AWS account behavior example:** RNN modeling login sequences — action1 → action2 → action3 → ... → suspicious action. If the sequence is 100 steps long, RNN can't remember what happened in step 1 by the time it processes step 100.

### 4.4 LSTM (Long Short-Term Memory)

**What it is:** Advanced RNN designed specifically to overcome the vanishing gradient problem using **gating mechanisms**.

**Core innovation:** A **cell state** (like a conveyor belt) carries long-term information through the sequence, with gates controlling what to keep, add, or output.

#### The 3 Gates

| Gate | Function | Analogy |
|---|---|---|
| **Forget Gate** | Decides what to erase from cell state | "Forget that the previous sentence was about fish" |
| **Input Gate** | Decides what new info to add to cell state | "Remember: we're now talking about fraud" |
| **Output Gate** | Decides what to output from cell state at this step | "For this word, the relevant context is X" |

#### RNN vs LSTM Comparison

| Feature | RNN | LSTM |
|---|---|---|
| Memory | Short-term only | Long-term + short-term |
| Vanishing gradient | Severe problem | Largely mitigated |
| Architecture | Simple loops | Cell state + 3 gates |
| Training | Easier, faster | More complex, slower |
| Context length | Limited | Much longer |
| Use cases | Simple sequence, time series | Translation, speech, sentiment, forecasting |

**AWS account takeover example:** LSTM modeling a session sequence — if an account normally does: browse → search → add-to-cart → checkout, but suddenly does: login-from-new-country → bulk-download → API-scraping, the LSTM's long-term memory can flag this as deviation from the established behavioral baseline.

### 4.5 Attention Mechanisms (Before Transformers)

**Context:** RNN/LSTM encoder-decoder models had a bottleneck — the entire input sequence had to be compressed into a single fixed-size vector before decoding. Long inputs lost information.

**Solution:** Attention mechanisms let the decoder **look back** at relevant parts of the input sequence while generating each output token.

#### Four Key Attention Papers (Pre-2017)

| Year | Paper | Key Contribution |
|---|---|---|
| **2014** | Bahdanau et al. | **Bahdanau Attention** — additive scoring, dynamic focus on input parts for translation; first practical attention mechanism |
| **2015** | Luong et al. | **Luong Attention** — dot-product scoring, computationally more efficient than Bahdanau |
| **2016** | Cheng et al. | **Self-Attention** — each word attends to all other words in the same sequence; enables parallel computation; foundation of Transformers |
| **2016** | Yang et al. | **Hierarchical Attention** — attention at word level AND sentence level; better for long documents |

**Why self-attention matters:** It removes the sequential bottleneck — all words can be processed in parallel (unlike RNN/LSTM which must go step-by-step). This is what makes Transformers (2017) possible.

---

## 5. Connections to Previous Weeks

| This week | Links to |
|---|---|
| Word2Vec word embeddings | Week 3: Neural networks — Word2Vec IS a shallow neural net |
| Vanishing gradient problem (RNN) | Motivates LSTM gates, and Transformers |
| Attention → Self-Attention | Foundation for Transformers, BERT, GPT (Weeks 5+) |
| BoW / TF-IDF for classification | Week 2: Supervised learning — these are just feature engineering approaches |

---

## 6. Quick Python Reference (NLTK basics)

```python
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.stem import PorterStemmer, SnowballStemmer
from nltk.corpus import wordnet

# Tokenization
tokens = word_tokenize("The cat sat on the mat")
# → ['The', 'cat', 'sat', 'on', 'the', 'mat']

# Stemming
ps = PorterStemmer()
ps.stem("running")   # → 'run'
ps.stem("studies")   # → 'studi'

# Lemmatization (requires wordnet corpus)
from nltk.stem import WordNetLemmatizer
lemmatizer = WordNetLemmatizer()
lemmatizer.lemmatize("studies", pos='n')  # → 'study' (noun)
lemmatizer.lemmatize("running", pos='v')  # → 'run' (verb)

# TF-IDF with scikit-learn
from sklearn.feature_extraction.text import TfidfVectorizer
docs = ["The cat sat on the mat", "The dog chased the cat", "The cat and the dog played"]
tfidf = TfidfVectorizer()
X = tfidf.fit_transform(docs)
# X is a sparse matrix, rows=documents, cols=vocabulary
```

---

## 7. Key Terms at a Glance

| Term | One-line definition |
|---|---|
| Tokenization | Splitting text into units (chars, words, sentences) |
| POS Tagging | Labeling each word with its grammatical role |
| Stemming | Chop off word endings to get rough root (may produce non-words) |
| Lemmatization | Context-aware reduction to dictionary base form |
| NER | Identifying and classifying named entities (person, org, location…) |
| BoW | Count how often each word appears; ignore order |
| N-Gram | Count sequences of n words; captures some local order |
| TF-IDF | Weight words by frequency in doc × rarity across corpus |
| One-Hot Encoding | Binary vector per word; no semantic relationships |
| Word2Vec | Dense vector embeddings; similar words cluster in space |
| CBOW | Predict target word from context words |
| Skip-Gram | Predict context words from target word |
| FastText | Word2Vec + character n-grams; handles OOV and misspellings |
| Cosine Similarity | Angular distance between vectors; semantic search metric |
| BERT | Contextualized embeddings; same word, different vectors per context |
| Markov Chain LM | Predict next word from previous n words (probability table) |
| RNN | Sequential neural net with memory loop; suffers vanishing gradient |
| LSTM | RNN + forget/input/output gates; handles long-term dependencies |
| Attention | Decoder looks back at relevant input positions; solves bottleneck |
| Self-Attention | Every word attends to every other word; enables parallelism |
