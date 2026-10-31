# Business Intelligence — Week 4 Lecture Notes
**Topic:** Multidimensional Data Model & OLAP Operators  
**Lecturer:** Prof. Dr. habil. Alexander Löser  
**Institution:** BHT Berlin, WS 2026/27  
**Date:** Oct 26, 2026

---

## 1. Multidimensional Data Model (MDDM)

Formal foundation for the data cube introduced in Week 2.

### 1.1 Three Core Concepts

| Concept | What it is | Example (AOL project) |
|---|---|---|
| **Measures** | Numbers you analyze | query count, click rate |
| **Dimensions** | Axes you slice along | Time, ICD Category, User |
| **Classification Hierarchies** | Aggregation ladder within a dimension | keyword → condition → ICD category → ALL |

### 1.2 Classification Scheme K (formal)

**K = (Ks, →s, Kk, →k)**

| Component | Meaning | Example |
|---|---|---|
| **Ks** | Set of classification *levels* | {day, month, year, ALL} |
| **→s** | Partial order on levels (fine → coarse) | day < month < year < ALL |
| **Kk** | Set of classification *nodes* (actual values) | {2006-03-01, "March 2006", 2006, …} |
| **→k** | Maps each node to its level | "March 2006" → month |

Think of levels as zoom levels, nodes as the actual data points at each level.

### 1.3 Classification Path P

A continuous, totally ordered sequence of levels from some level up to ALL.

- No skipping levels, no branching within a path
- Example month path: `day → month → quarter → year → ALL`
- Example week path: `day → calendar_week → year → ALL`

One classification scheme can support multiple paths — the paths are different routes through the hierarchy.

### 1.4 Dimension D

**D = (K, {P₁, …, Pⱼ})**

A dimension = classification scheme K + the valid paths through it.

The **Time** dimension in our AOL project:
- Scheme: levels = {second, minute, hour, day, week, month, year, ALL}
- Paths: day→month→year or day→week→year

### 1.5 Granularity G

**G = {D₁.k₁, …, Dₙ.kₙ}** — one classification level per dimension

Constraint: no level may be functionally determined by another level in G.

| Granularity example | Valid? | Why |
|---|---|---|
| {Time.day, Category.keyword} | ✅ Valid | One level per dimension |
| {Time.month, Category.condition} | ✅ Valid | One level per dimension |
| {Time.month, Time.day} | ❌ Invalid | Day determines month (functional dependency) |

**Granularity = the grain of your cube.** Each cell = one combination at this grain.

### 1.6 Cube C

**C = (G, F)** — a granularity G + set of measure functions F

Each cell C(x₁, …, xₙ) holds measure values (m₁, …, mₖ).

### 1.7 Aggregation Options

| Option | Strategy | Trade-off |
|---|---|---|
| **Preaggregation** | Pre-compute and store aggregates at every hierarchy level | Fast reads, but stale if source changes; extra storage |
| **Finest Granularity** | Store only atomic data; compute aggregates on-the-fly | Always fresh; heavier compute per query |

Real-world: materialized views = preaggregation. Stock team in 2021 example used `MATERIALIZED_STOCK_SEARCHES` for exactly this.

---

## 2. OLAP Operations

Seven standard operations for navigating a cube:

| Operation | Granularity | Description |
|---|---|---|
| **Rollup** (Aggregation) | Reduces (coarser) | Go UP the hierarchy; aggregate with SUM/AVG/COUNT |
| **Drill-Down** (Refinement) | Increases (finer) | Go DOWN the hierarchy; see more detail |
| **Slice** | Unchanged | Fix one dimension to a single value |
| **Dice** | Unchanged | Filter on multiple dimensions simultaneously |
| **Pivot** (Rotation) | Unchanged | Swap/reorder dimensions — changes view, not data |
| **Drill-Across** | — | Query across multiple cubes |
| **Drill-Through** | — | Access raw data below the cube |

**Key distinction:** Slice, Dice, Pivot do not change granularity. Only Rollup and Drill-Down move through the hierarchy.

### Operation examples (mental health project)

| Operation | Example |
|---|---|
| Rollup | keyword → condition → ICD category → ALL |
| Drill-Down | month → week → day |
| Slice | Fix dimension to: Category = "Depression (F32-F33)" |
| Dice | Filter: month = March AND category = Anxiety |
| Pivot | Swap rows/columns: show categories as rows, months as columns |

---

## 3. ROLLUP in SQL (Exasol)

ROLLUP is the SQL implementation of the Rollup operation.

### Basic syntax

```sql
SELECT T.year_id, T.month_id, T.day_id, COUNT(*) AS searches
FROM FACT F
JOIN TIMEDIM T ON F.time_id = T.time_id
GROUP BY ROLLUP(T.year_id, T.month_id, T.day_id);
```

**What ROLLUP produces** (hierarchy: year → month → day):

| year_id | month_id | day_id | searches | Meaning |
|---|---|---|---|---|
| 2006 | 3 | 15 | 42 | March 15 detail |
| 2006 | 3 | NULL | 1,200 | March subtotal |
| 2006 | NULL | NULL | 14,000 | 2006 subtotal |
| NULL | NULL | NULL | 36,000,000 | Grand total (EVERYTHING) |

**NULL in a ROLLUP output = aggregate row, not missing data.**

### Conditional ROLLUP

```sql
GROUP BY ROLLUP(
  region_id,
  CASE WHEN shop IN ('Berlin', 'Hamburg') THEN shop ELSE 'Others' END
)
```

Collapses all non-Berlin/Hamburg shops into "Others" before rolling up.

### Mental health ROLLUP example

```sql
SELECT 
    MH.icd_broad_category,
    MH.icd_condition,
    MH.keyword,
    COUNT(*) AS searches
FROM FACT F
JOIN MENTAL_HEALTH_KEYWORDS MH ON LOWER(F.query) LIKE '%' || MH.keyword || '%'
GROUP BY ROLLUP(MH.icd_broad_category, MH.icd_condition, MH.keyword)
ORDER BY searches DESC;
```

---

## 4. ROLLUP vs CUBE vs GROUPING SETS

| Operator | What it produces | When to use |
|---|---|---|
| `ROLLUP(A, B, C)` | (A,B,C), (A,B), (A), () — 4 groupings, hierarchy-ordered | One dimension hierarchy (ICD taxonomy, time hierarchy) |
| `CUBE(A, B, C)` | All 2³ = 8 combinations of A/B/C present/absent | All cross-combinations across independent dimensions |
| `GROUPING SETS((A,B),(A),(B),())` | Exactly the listed groupings | Full custom control |

**For the mental health project:**
- ROLLUP → ICD taxonomy rollup (keyword → condition → category → ALL)
- CUBE → day_of_week × hour cross-analysis (time heatmap)

---

## 5. Window Functions for Session Analysis

Window functions aggregate without collapsing rows — critical for session analysis (professor's stated interest).

```sql
-- 7-day rolling average of mental health searches
SELECT
    T.day_of_year,
    COUNT(*) AS daily_count,
    AVG(COUNT(*)) OVER (
        ORDER BY T.day_of_year
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS rolling_7day_avg
FROM FACT F
JOIN TIMEDIM T ON F.time_id = T.time_id
JOIN MENTAL_HEALTH_KEYWORDS MH ON LOWER(F.query) LIKE '%' || MH.keyword || '%'
GROUP BY T.day_of_year;

-- LAG: look at previous query within a user session
SELECT
    anonid, query, querytime,
    LAG(query) OVER (PARTITION BY anonid ORDER BY querytime) AS prev_query
FROM FACT;
```

---

## 6. Exam Checkpoints

1. **Name the three core MDDM components.**  
   → Measures, Dimensions, Classification Hierarchies

2. **What is a Granularity?**  
   → One classification level per dimension; no functional dependencies between levels

3. **What does ROLLUP produce that plain GROUP BY doesn't?**  
   → Subtotal rows at each hierarchy level + grand total; NULL marks aggregate rows

4. **How does Slice differ from Dice?**  
   → Slice: fix one dimension to one value. Dice: filter across multiple dimensions simultaneously.

5. **What are the two aggregation options and their trade-offs?**  
   → Preaggregation: fast but stale/storage-heavy. Finest Granularity: fresh but compute-heavy.

6. **ROLLUP(A,B,C) vs CUBE(A,B,C) — how many groupings?**  
   → ROLLUP: 4 (hierarchy path). CUBE: 8 (all combinations).

---

## 7. Project — 5 Analysis Questions (Shotaro's contribution)

### Q1: When do mental health searches peak?

**Question:** What is the distribution of mental health searches by day of week and hour — weekday vs weekend, and which hours?

**Operators:** `ROLLUP(day_of_week, hour)` on TIMEDIM  
**External data:** MENTAL_HEALTH_KEYWORDS table (keyword → ICD code)  
**Expected insight:** Late-night peaks (insomnia/crisis) or Sunday-evening spikes (pre-week dread)?

```sql
SELECT T.day_of_week, T.hour, COUNT(*) AS mh_searches
FROM FACT F
JOIN TIMEDIM T ON F.time_id = T.time_id
JOIN MENTAL_HEALTH_KEYWORDS MH ON LOWER(F.query) LIKE '%' || MH.keyword || '%'
GROUP BY ROLLUP(T.day_of_week, T.hour)
ORDER BY T.day_of_week, T.hour;
```

---

### Q2: Which ICD-10 categories dominate, and does it shift over time?

**Question:** Using the ICD-10 taxonomy as classification hierarchy, which conditions attract the most searches — and does distribution shift March → June?

**Operators:** `ROLLUP(icd_broad_category, icd_condition, keyword)` + month filter  
**Expected insight:** Do anxiety/depression dominate? Does Mental Health Month (May) shift informational vs crisis searches?

```sql
SELECT 
    MH.icd_broad_category, MH.icd_condition, MH.keyword,
    T.month, COUNT(*) AS searches
FROM FACT F
JOIN TIMEDIM T ON F.time_id = T.time_id
JOIN MENTAL_HEALTH_KEYWORDS MH ON LOWER(F.query) LIKE '%' || MH.keyword || '%'
GROUP BY ROLLUP(MH.icd_broad_category, MH.icd_condition, MH.keyword), T.month
ORDER BY searches DESC;
```

---

### Q3: Do mental health searchers find what they need? (Click behavior)

**Question:** What fraction of mental health searches result in a click vs. no click (ItemRank = 0)? Does click rate vary by ICD category?

**Operators:** `CUBE(icd_broad_category, click_status)` + `PARTITION BY` for percentage  
**Expected insight:** Are crisis searches (F43.1) failing to deliver clickable results — meaning users don't find help?

```sql
SELECT 
    MH.icd_broad_category,
    CASE WHEN F.item_rank = 0 THEN 'no_click' ELSE 'clicked' END AS click_status,
    COUNT(*) AS cnt,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (
        PARTITION BY MH.icd_broad_category
    ), 1) AS pct_of_category
FROM FACT F
JOIN MENTAL_HEALTH_KEYWORDS MH ON LOWER(F.query) LIKE '%' || MH.keyword || '%'
GROUP BY CUBE(
    MH.icd_broad_category,
    CASE WHEN F.item_rank = 0 THEN 'no_click' ELSE 'clicked' END
);
```

---

### Q4: Did a 2006 event cause a mental health search spike?

**Question:** Does daily mental health search volume show detectable spikes in March–June 2006? Can spikes be correlated to news events (e.g. Mental Health Month in May)?

**Operators:** Window function `ROWS BETWEEN 6 PRECEDING AND CURRENT ROW` for rolling avg  
**Expected insight:** Any day where volume > 2× rolling average is a candidate event — verify against 2006 news archives.

```sql
SELECT 
    T.month, T.day_of_year,
    MH.icd_broad_category,
    COUNT(*) AS daily_searches,
    AVG(COUNT(*)) OVER (
        PARTITION BY MH.icd_broad_category
        ORDER BY T.day_of_year
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS rolling_7day_avg
FROM FACT F
JOIN TIMEDIM T ON F.time_id = T.time_id
JOIN MENTAL_HEALTH_KEYWORDS MH ON LOWER(F.query) LIKE '%' || MH.keyword || '%'
GROUP BY T.month, T.day_of_year, MH.icd_broad_category
ORDER BY T.day_of_year;
```

---

### Q5: Do users escalate from mild to crisis queries within a session?

**Question:** Within a user's session, do mental health searchers start with mild symptom queries and escalate toward crisis terms, or do crisis searches appear from the start?

**Operators:** `LAG() OVER (PARTITION BY anonid ORDER BY querytime)` — session window  
**Why:** Professor's stated #1 interest. Also mirrors fraud/risk session analysis — the sequence of actions tells a story.

```sql
WITH mh_session AS (
    SELECT
        F.anonid, F.query, F.querytime,
        MH.icd_broad_category,
        MH.severity_level,  -- 1=mild, 2=moderate, 3=crisis (add to MENTAL_HEALTH_KEYWORDS)
        LAG(MH.severity_level) OVER (
            PARTITION BY F.anonid ORDER BY F.querytime
        ) AS prev_severity
    FROM FACT F
    JOIN MENTAL_HEALTH_KEYWORDS MH ON LOWER(F.query) LIKE '%' || MH.keyword || '%'
)
SELECT
    CASE 
        WHEN prev_severity IS NULL THEN 'first_mh_query'
        WHEN severity_level > prev_severity THEN 'escalation'
        WHEN severity_level < prev_severity THEN 'de-escalation'
        ELSE 'stable'
    END AS session_trend,
    COUNT(*) AS transitions
FROM mh_session
GROUP BY session_trend
ORDER BY transitions DESC;
```

**Expected insight:** Does a typical session progress from "anxiety symptoms" → "anxiety medication" → "can't cope anymore" → "crisis hotline"? A positive escalation finding would be a standout result.
