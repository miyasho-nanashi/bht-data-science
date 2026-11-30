# Business Intelligence — Week 9
**Topic:** Group Project Presentations  
**Date:** Nov 30, 2026

---

## Session format

This week was project presentations — no new lecture content. Each group presented their BI project (star schema, queries, findings) for 12 minutes. Professor focused feedback on query architecture, not on the actual findings.

---

## Our presentation: "Searching for Help"

**Team:** Xavier Darroman, Shotaro Miyazaki, Julian Hergoss  
**Dataset:** 2006 AOL search log — 28.7M searches (36.4M rows, deduplicated)  
**Topic:** Mental health search behaviour  
**Repo:** https://github.com/julianbht/uni-ma-business-intelligence

### Star schema

```
FACT_SEARCH (one row per search, 28.7M rows)
├── DIM_DATE        (weekday, month, holiday)
├── DIM_TIME_OF_DAY (hour, time band)
├── DIM_USER        (activity, bot flag)
├── DIM_WEATHER     (NOAA rain share per day)
├── DIM_TOPIC       (Wikidata MH terms) ← n:m via BRIDGE_QUERY_TOPIC
└── DIM_PET_TERM    (Wikidata breeds + pet terms) ← n:m via BRIDGE_QUERY_PET_TERM
```

### Q1 — Monthly overview (Shotaro)

**Question:** How many searches are about mental health, and does it change month to month?

**Key design decisions:**
- CTE `mh_queries` pre-computes all QUERY_IDs matching DIM_TOPIC terms
- LEFT JOIN (not INNER JOIN) to keep all 28.7M searches as denominator
- `GROUP BY ROLLUP(MONTH_NAME)` — hierarchy: Day → Month → ALL
- NULL in result = aggregate row (grand total), not missing data

**Result:** 1 in 500 searches is MH-related. Stable 0.20% across March–May.

```sql
WITH mh_queries AS (SELECT DISTINCT QUERY_ID FROM BRIDGE_QUERY_TOPIC)
SELECT d.MONTH_NAME,
    COUNT(*) AS SEARCHES,
    COUNT(mh.QUERY_ID) AS MH_SEARCHES,
    COUNT(DISTINCT CASE WHEN mh.QUERY_ID IS NOT NULL THEN f.USER_ID END) AS MH_USERS,
    ROUND(100 * COUNT(mh.QUERY_ID) / COUNT(*), 2) AS SHARE
FROM FACT_SEARCH f
JOIN DIM_DATE d ON f.DATE_ID = d.DATE_ID
JOIN DIM_USER u ON f.USER_ID = u.USER_ID
LEFT JOIN mh_queries mh ON f.QUERY_ID = mh.QUERY_ID
WHERE NOT u.IS_BOT
GROUP BY ROLLUP (d.MONTH_NAME);
```

### Q2 — Weekday + time band (Shotaro)

**Question:** On which weekday do people search most for mental health?

**Key design decisions:**
- Two separate dimensions: DIM_DATE (calendar) and DIM_TIME_OF_DAY (clock) — independent concepts
- `SUM(IS_MENTAL_HEALTH)` instead of COUNT — IS_MENTAL_HEALTH is a pre-computed 0/1 flag in FACT_SEARCH, no extra join needed
- `GROUP BY ROLLUP(WEEKDAY_NAME, TIME_BAND)` — two-level hierarchy
  - Level 1: Weekday + TimeBand (detail)
  - Level 2: Weekday subtotal (used for the chart)
  - Level 3: Grand total

**Result:** Mondays peak (37.3 per 100k), Saturdays lowest (29.1 per 100k).

```sql
SELECT d.WEEKDAY_NAME, tod.TIME_BAND,
    ROUND(100000 * SUM(f.IS_MENTAL_HEALTH) / COUNT(*), 1) AS PER_100K
FROM FACT_SEARCH f
JOIN DIM_DATE d ON f.DATE_ID = d.DATE_ID
JOIN DIM_TIME_OF_DAY tod ON f.HOUR_ID = tod.HOUR_ID
JOIN DIM_USER u ON f.USER_ID = u.USER_ID
WHERE NOT u.IS_BOT
GROUP BY ROLLUP (d.WEEKDAY_NAME, tod.TIME_BAND);
```

### Q3 — Cats vs dogs (Shotaro)

**Question:** Are cat people more anxious than dog people?

**Key design decisions:**
- CAT_PERSON / DOG_PERSON derived — not stored columns. Built from DIM_PET_TERM via BRIDGE_QUERY_PET_TERM (n:m because one search can match multiple pet terms)
- Threshold >= 2 searches to filter noise (one accidental match doesn't count)
- `GROUP BY CUBE(CAT_PERSON, DOG_PERSON)` — CUBE not ROLLUP because cat and dog are independent dimensions, not a hierarchy. Gives all 4 combinations.

**Result:** Cat people 13.3% vs dog people 11.7% searched for mental health.

```sql
WITH users AS (
    SELECT
        CASE WHEN p.CAT_SEARCHES >= 2 THEN 'yes' ELSE 'no' END AS CAT_PERSON,
        CASE WHEN p.DOG_SEARCHES >= 2 THEN 'yes' ELSE 'no' END AS DOG_PERSON,
        m.USER_ID AS MH_USER_ID
    FROM DIM_USER u
    LEFT JOIN pet_searches p ON u.USER_ID = p.USER_ID
    LEFT JOIN mh_users m ON u.USER_ID = m.USER_ID
    WHERE NOT u.IS_BOT
)
SELECT CAT_PERSON, DOG_PERSON, COUNT(*) AS USERS,
    ROUND(100 * COUNT(MH_USER_ID) / COUNT(*), 1) AS MH_SHARE
FROM users
GROUP BY CUBE (CAT_PERSON, DOG_PERSON);
```

---

## What the professor cared about

- **Query architecture over findings** — he was not interested in which weekday was highest; he wanted to hear WHY you chose ROLLUP vs CUBE, LEFT vs INNER JOIN, which dimension hierarchy you traversed
- **Key concepts tested:** dimension, classification hierarchy, granularity, ROLLUP vs CUBE, NULL in aggregate rows, bridge tables for n:m
- **Feedback:** presentation matched what he was expecting — dimension/hierarchy reasoning was clear

---

## Key concepts to remember

| Concept | Definition | Project example |
|---|---|---|
| Dimension | Axis you slice the fact table along | DIM_DATE, DIM_USER, DIM_PET_TERM |
| Classification hierarchy | Levels within a dimension that roll up | Day → Month → ALL |
| Granularity | One level per dimension in a query | {DIM_DATE.month, —} |
| ROLLUP | Traverses a hierarchy upward | Month → ALL |
| CUBE | All cross-combinations of independent dimensions | CAT × DOG |
| NULL in ROLLUP result | Aggregate row, not missing data | Total row in Q1 |
| Bridge table | Handles n:m between fact and dimension | BRIDGE_QUERY_TOPIC, BRIDGE_QUERY_PET_TERM |
