# Business Intelligence — Week 5 Lecture Notes
**Topic:** Aggregate Functions, CUBE/GROUPING SETS, Analytical Window Functions  
**Lecturer:** Prof. Dr. habil. Alexander Löser  
**Institution:** BHT Berlin, WS 2026/27  
**Date:** Nov 2, 2026

---

## Overview

Continuation of OLAP Operators (Part 2 of 2):
1. Aggregate Functions (types, classification, statistical functions)
2. Advanced Operators: CUBE, GROUPING SETS
3. Analytical Window Functions: OVER, PARTITION, RANK

---

## 1. Aggregate Functions

### 1.1 Three Function Types for Measures

| Type | What it does | Examples |
|---|---|---|
| **Scalar** | Row-by-row arithmetic | `amount * price * tax_rate` |
| **Aggregate** | Compresses many rows → one value | `SUM()`, `AVG()`, `MIN()`, `MAX()`, `COUNT()` |
| **Order-based** | KPIs that depend on ordering | `MEDIAN()`, `TOP(n)`, cumulation |

**Formal definition of aggregate function H:**  
`H : 2^(dom(X1) × ... × dom(Xn)) → dom(Y)`  
It maps a *set* of tuples to a single value.

### 1.2 Aggregation Measure Types

The type of measure determines which aggregate functions are valid:

| Type | What it represents | Valid functions |
|---|---|---|
| **Flow** (stack) | Event at time T — something that happens | SUM, AVG, MIN, MAX, COUNT — all OK |
| **Floor** (state) | State at time T — a snapshot/count | All OK, **except** SUM over time dimension |
| **Value Per Unit** | Property at time T — a rate or price | **Only** MIN, MAX, AVG — never SUM |

**Why does Value Per Unit forbid SUM?**  
Summing exchange rates or prices across regions/periods produces a meaningless number. A beer price of €3 in Berlin and €4 in Hamburg doesn't mean the total price is €7.

**For our AOL project:**
- Query count = **Flow** (events happening) — SUM across time is fine
- Active users per day = **Floor** (state) — SUM by day OK, SUM over years is wrong
- Average query length in characters = **Value Per Unit** — only MIN/MAX/AVG

### 1.3 Type Compatibility Matrix

| | Flow (stack) | Floor | Value Per Unit |
|---|---|---|---|
| **MIN / MAX** | ✅ | ✅ | ✅ |
| **SUM** | ✅ | Time dim: ❌ / Other: ✅ | ❌ Never |
| **AVG** | ✅ | ✅ | ✅ |

### 1.4 Two Key Aggregation Properties

**Disjunction:** Each measure value contributes *exactly once* to a result.  
→ No double-counting. If you SUM sales by product AND by region in the same query, a beer sale in Kreuzberg must not count twice.

**Completeness:** Higher-level aggregates can be *fully computed* from lower-level values.  
→ Total wine region sales (431) = Rheinhessen (152) + Saale-Unstrut (98) + Moselle (161) + other (20). No data is "missing" at a higher level.

### 1.5 Aggregation Function Classification

| Class | Definition | Examples |
|---|---|---|
| **Distributive** | `f(X) = f(f(X₁), f(X₂), ..., f(Xₙ))` — can aggregate sub-results | SUM, COUNT, MIN, MAX |
| **Algebraic** | Computable from a *fixed set* of sub-aggregates | AVG (needs SUM + COUNT), STDDEV, MaxN |
| **Holistic** | Must be computed from *raw data only* — no sub-result shortcut | MEDIAN, RANK, PERCENTILE |

**Why this matters for performance:**  
Distributive functions → can pre-aggregate and combine. Holistic → must scan all raw data every time (expensive in a 36M row AOL dataset).

### 1.6 Statistical Aggregate Functions in Exasol

SQL:2003 added statistical functions — all available in Exasol:

| Function | What it computes |
|---|---|
| `VAR_POP(x)` | Population variance |
| `STDDEV_POP(x)` | Population standard deviation |
| `COVAR_POP(x, y)` | Population covariance between x and y |
| `CORR(x, y)` | Pearson correlation coefficient |

Each has a `_SAMP` variant applying Bessel's correction (divides by n−1 instead of n) for sample estimates.

**Covariance** — is there a linear relationship between two variables?

```sql
SELECT COVAR_POP(V_NumbersSold, P_Salesprice)
FROM Sales, product
WHERE V_Product_ID = P_ID
```

Values close to 0 ≈ no meaningful relationship (statistical accident).  
Problem: covariance is not normalized — a large value might just mean large-scale numbers.

**Correlation coefficient (Pearson's r)** — normalized strength of linear relationship:

```sql
SELECT CORR(P_Salesprice, P_purchaseprice), P_Productgroup
FROM Sales, product
WHERE V_Product_ID = P_ID
GROUP BY P_Productgroup
```

`r ∈ [-1, 1]` where:
- `|r| ≥ 0.5` → moderate to strong correlation
- `r = 0` → no linear correlation
- `r = 1` or `r = -1` → perfect linear correlation

**For the mental health project:** Could use `CORR(mental_health_searches, day_of_year)` to check if searches have a linear trend across the dataset's time window.

---

## 2. Advanced Operators: CUBE and GROUPING SETS

### 2.1 CUBE Operator

CUBE generates **all possible** grouping combinations from the listed attributes.

```sql
SELECT pg_id, SHOP_ID, sum(amount * price)
FROM sales S ...
GROUP BY CUBE(S.pg_id, S.shop_id, T.year_id)
```

With 3 attributes → 2³ = 8 grouping combinations:
- (pg, shop, year), (pg, shop, ALL), (pg, ALL, year), (ALL, shop, year)
- (pg, ALL, ALL), (ALL, shop, ALL), (ALL, ALL, year), (ALL, ALL, ALL)

**NULL = aggregate marker** — same as ROLLUP.

### 2.2 CUBE Complexity

CUBE is **expensive**. With N attributes:

| Metric | Formula |
|---|---|
| Number of grouping combinations | 2^N |
| Total output rows (cardinality) | ∏ (Cᵢ + 1) where Cᵢ = distinct values of attribute i |

Example: 10 product groups × 5 shops × 4 years → CUBE cardinality = 11 × 6 × 5 = 330 rows.

**Use CUBE when:** You need all cross-dimensional analyses (no hierarchy — truly independent dimensions).  
**Use ROLLUP when:** You have a strict hierarchy (keyword → condition → ICD category).

### 2.3 GROUPING SETS

The parent operator — CUBE and ROLLUP are both special cases of GROUPING SETS.

```sql
GROUP BY GROUPING SETS ((year_id, month_id, day_id),
                        (year_id, month_id),
                        (year_id),
                        ())
-- This is exactly equivalent to:
GROUP BY ROLLUP(year_id, month_id, day_id)
```

**Why use GROUPING SETS directly?**  
When you want a non-standard mix — e.g. (pg × shop), (pg only), but *not* (shop only):

```sql
GROUP BY GROUPING SETS ((S.pg_id), (S.shop_id))
```

Output:
| pg_id | shop_id | sales |
|---|---|---|
| beer | ALL | 300 |
| Wine | ALL | 450 |
| ALL | Kreuzberg | 350 |
| ALL | Charlottenburg | 400 |

**Key relationships:**
- `ROLLUP(A,B,C)` = `GROUPING SETS ((A,B,C),(A,B),(A),())`
- `CUBE(A,B,C)` = `GROUPING SETS` of all 2³ combinations
- GROUPING SETS = one table scan of fact table (efficient)
- Equivalent to multiple GROUP BY queries UNIONed — but faster

---

## 3. Analytical Window Functions

Window functions compute aggregates per row *without* collapsing the result — the key difference from GROUP BY.

### 3.1 Why Window Functions?

Three SQL3 use cases:

| Use case | Example |
|---|---|
| Ratio to total | Sales per day as % of total sales |
| Ranking within a partition | Rank daily sales within each year |
| Moving average | 3-month rolling average |

**Old way (subquery):**
```sql
SELECT S.day_id, sum(amount) AS day_sum, day_sum / T.all_sum
FROM sales S,
     (SELECT sum(amount) AS all_sum FROM sales S) T
GROUP BY S.day_id;
```
Scans the table twice — inefficient.

**New way (OVER):**
```sql
SELECT S.day_id, sum(amount) AS day_sum,
       day_sum / (sum(amount) OVER ())
FROM S sales
GROUP BY S.day_id;
```
Single scan — `OVER()` with no parameters = grand total.

### 3.2 OVER() Variations

| Syntax | Scope of the window |
|---|---|
| `OVER()` | All tuples — grand total |
| `OVER(PARTITION BY x)` | All tuples within the same partition of x |
| `OVER(ORDER BY x)` | Tuples from first up to current (cumulative) |
| `OVER(PARTITION BY x ORDER BY y)` | Cumulative within each partition of x |

**PARTITION BY example — ratio to yearly total:**
```sql
SELECT S.day_id,
       sum(amount) AS day_sum,
       sum(amount) OVER (PARTITION BY YEAR(S.day_id)) AS year_sum,
       day_sum / year_sum AS ratio
FROM sales S
GROUP BY S.day_id;
```
Each day's sales shown alongside its year's total → ratio.

**ORDER BY inside OVER — cumulative sum:**
```sql
SELECT S.day_id,
       sum(amount) AS day_sum,
       sum(amount) OVER (ORDER BY S.day_id) AS cum_sum,
       sum(amount) OVER (PARTITION BY S.month_id ORDER BY S.day_id) AS cumm_sum
FROM sales S
GROUP BY S.day_id;
```
`cum_sum` = running total across all days.  
`cumm_sum` = running total restarted each month.

### 3.3 RANK and DENSERANK

`RANK()` returns the position of the current tuple in an ordered window.

```sql
SELECT D.day_id, D.dsum,
       DENSERANK() OVER (ORDER BY dsum DESC) AS rank
FROM daysum D
ORDER BY D.day_id;
```

| Function | Behavior with ties |
|---|---|
| `RANK()` | Tied values get same rank; next rank skips (1, 1, 3, 4...) |
| `DENSERANK()` | Tied values get same rank; no gap (1, 1, 2, 3...) |
| `NTILE(n)` | Divides rows into n buckets (percentile-style) |

### 3.4 Dynamic Windows (ROWS BETWEEN)

Explicitly define the frame — used for **moving averages**:

```sql
AVG(amount) OVER (ORDER BY D.day_id
                  ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING)
```

| Frame keyword | Meaning |
|---|---|
| `UNBOUNDED PRECEDING` | From the very first row |
| `UNBOUNDED FOLLOWING` | To the very last row |
| `k PRECEDING` | k rows before the current row |
| `k FOLLOWING` | k rows after the current row |
| `CURRENT ROW` | The current row itself |

**Full example — three moving averages:**
```sql
SELECT D.day_id, D.dsum,
    AVG(amount) OVER (ORDER BY D.day_id
                      ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING) AS three_day_avg,
    AVG(amount) OVER (PARTITION BY month(D.day_id)) AS month_avg,
    AVG(amount) OVER (ORDER BY D.day_id
                      ROWS BETWEEN 30 PRECEDING AND CURRENT ROW) AS prev_30_avg
FROM daysum D
ORDER BY D.day_id;
```

### 3.5 Nested ROLLUP + CUBE

Operators can be nested:
```sql
GROUP BY ROLLUP(year, month, day, CUBE(pg_id, shop_id))
```
Rolls up time hierarchy, then all combinations of product group × shop at each level.

---

## 4. Exam Checkpoints

### Checkpoint: Aggregate Functions + CUBE

1. **Name three aggregate function types and give AOL examples:**
   - Flow: `COUNT(*)` per day — query events
   - Algebraic: `AVG(query_length)` — needs SUM + COUNT
   - Holistic: `MEDIAN(session_length)` — must process raw data

2. **Explain ROLLUP vs CUBE vs GROUPING SETS for AOL:**
   - ROLLUP: ICD-10 hierarchy rollup (keyword → condition → category)
   - CUBE: day_of_week × hour cross-heatmap (all combinations)
   - GROUPING SETS: custom combo — e.g. (ICD category only) + (day_of_week only) without all their combinations

### Checkpoint: Analytical Functions

3. **Examples of partitioning AOL data:**
   - `PARTITION BY anonid` → per-user analysis
   - `PARTITION BY month` → within-month aggregates
   - `PARTITION BY icd_broad_category` → per-condition analysis

4. **Where ranking makes sense in AOL:**
   - `RANK() OVER (PARTITION BY icd_broad_category ORDER BY search_count DESC)` → top keywords per mental health category
   - `DENSERANK() OVER (PARTITION BY anonid ORDER BY querytime)` → number each query in a user's session

5. **Apply window functions to a session model:**
   ```sql
   -- Simplified session model: all queries by same anonid ordered by time
   SELECT
       anonid, query, querytime,
       LAG(query) OVER (PARTITION BY anonid ORDER BY querytime) AS prev_query,
       ROW_NUMBER() OVER (PARTITION BY anonid ORDER BY querytime) AS query_pos_in_session
   FROM FACT;
   ```
   Note: This is "potentially oversimplified" — real sessions need a time gap threshold to detect session boundaries (e.g. >30 min gap = new session).

---

## 5. Complete Window Function Reference

```
aggregate_fn OVER (
    [PARTITION BY partition_expr]    -- defines groups
    [ORDER BY sort_expr]             -- defines order within group
    [ROWS BETWEEN frame_start        -- defines window frame
              AND frame_end]
)

frame_start / frame_end:
    UNBOUNDED PRECEDING
    n PRECEDING
    CURRENT ROW
    n FOLLOWING
    UNBOUNDED FOLLOWING
```

Available aggregate functions in Exasol:  
`AVG`, `CORR`, `COUNT`, `COVAR_POP`, `COVAR_SAMP`, `FIRST_VALUE`, `GROUP_CONCAT`, `GROUPING[_ID]`, `MAX`, `MEDIAN`, `MIN`, `PERCENTILE_CONT`, `PERCENTILE_DISC`, `REGR_*`, `STDDEV`, `STDDEV_POP`, `STDDEV_SAMP`, `SUM`, `VAR_POP`, `VAR_SAMP`, `VARIANCE`
