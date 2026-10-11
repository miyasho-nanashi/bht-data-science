# Evaluation Metrics Cheat Sheet
**Course:** Data Science Platforms | Week 1
**Context:** Binary classification (yes/no, fraud/legit, spam/not spam)

---

## Confusion Matrix

```
                  Predicted YES    Predicted NO
  Actual YES          TP               FN
  Actual NO           FP               TN
```

| Term | Full name | Meaning |
|---|---|---|
| TP | True Positive | Model said fraud → actually fraud |
| FP | False Positive | Model said fraud → actually legit (false alarm) |
| FN | False Negative | Model said legit → actually fraud (missed it) |
| TN | True Negative | Model said legit → actually legit |

---

## Metrics

| Metric | Formula | Question it answers |
|---|---|---|
| **Accuracy** | (TP + TN) / all | How often is the model right overall? |
| **Precision** | TP / (TP + FP) | When it flags fraud, how often is it actually fraud? |
| **Recall** | TP / (TP + FN) | Of all real fraud cases, how many did it catch? |

---

## Worked Example — Spam Filter

100 emails: 30 spam, 70 legit.
Model catches 20 spam, misses 10, wrongly flags 5 legit emails.

| | Predicted Spam | Predicted Not Spam |
|---|---|---|
| **Actually Spam** | TP = 20 | FN = 10 |
| **Actually Not Spam** | FP = 5 | TN = 65 |

- **Accuracy** = (20 + 65) / 100 = **85%**
- **Precision** = 20 / 25 = **80%** — 80% of flagged emails are real spam
- **Recall** = 20 / 30 = **67%** — caught 67% of all real spam

---

## Fraud Detection Context (eBay/AWS)

| Metric | Fraud meaning | Cost of getting it wrong |
|---|---|---|
| **Precision** | Of sellers we flag as risky, how many actually are? | Low precision = too many good sellers wrongly blocked (bad UX) |
| **Recall** | Of all fraudulent sellers, how many did we catch? | Low recall = real fraudsters slip through (financial loss) |

**The tradeoff:** You can't maximize both. Tightening your threshold raises precision but lowers recall (fewer flags, more misses). Loosening it raises recall but lowers precision (more flags, more false alarms).

In fraud systems you usually care more about **recall** (catching fraud) — but not at the cost of blocking huge numbers of legitimate users.

---

## Accuracy alone is misleading

If only 1% of transactions are fraud, a model that predicts "not fraud" for everything gets 99% accuracy — but catches zero fraud. Always check precision and recall separately when classes are imbalanced (which they always are in fraud).
