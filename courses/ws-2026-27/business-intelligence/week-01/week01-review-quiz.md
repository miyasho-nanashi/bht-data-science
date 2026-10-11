# Business Intelligence — Week 1 Review Quiz
**Course:** Business Intelligence | BHT Berlin WiSe 2026/27
**Instructor:** Prof. Dr. habil. Alexander Löser

---

## Q1 — AOL Dataset: ItemRank = 0

The AOL dataset has columns: UserID, Query, QueryTime, ItemRank, ClickURL.
What does ItemRank = 0 mean, and what could you detect with it?

**Answer:**
ItemRank = position of the result the user clicked (1 = first result). **ItemRank = 0 = no click** — user searched but left without clicking anything.

**Analysis uses:**
- High query volume + near-zero click rate = likely bot/price scraper (no human clicks, just querying)
- Session abandonment patterns — users who never find what they want
- Prof. Löser's interest: user session analysis, search intent, when users give up

**Fraud parallel:** A buyer who files an immediate chargeback on an item they never previously searched for — no exploration phase, straight to purchase and dispute — is a strong fraud signal. Same behavioral pattern logic.

---

## Q2 — OLAP SQL Extensions

What does each do?

- `ROLLUP`
- `CUBE`
- `PARTITION BY`

**Answers:**

**ROLLUP** — subtotals along a hierarchy
```sql
GROUP BY ROLLUP(year, month, day)
-- gives totals per day → per month → per year → grand total
-- like Excel pivot that auto-sums at each level
```
Fraud example: fraud cases by day, rolled up to month, rolled up to quarter — one query.

**CUBE** — every possible combination of subtotals
```sql
GROUP BY CUBE(country, category, seller_tier)
-- gives: country+category, country+tier, category+tier, each alone, grand total
-- more powerful than ROLLUP, more rows
```

**PARTITION BY** — calculate within a group without collapsing rows
```sql
ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY query_time)
-- numbers each query per user in time order, rows stay intact
```
Fraud example: rank each listing by a seller ordered by time → find sellers who listed 50+ items in their first hour.

**Your existing SQL knowledge:** CTEs, JOINs, GROUP BY, UNION, WHERE — standard SQL. ROLLUP/CUBE are extensions on top of GROUP BY that most warehouses support (Redshift, BigQuery, Exasol) but rarely used because most analysts don't know they exist.

---

## Q3 — Search Behavior Model

Three stages: Lookup / Learn / Investigate. Give a real example of each.

**Answer (eBay buyer example):**
- **Lookup** — searches "iPhone 13 128GB unlocked space grey" — knows exactly what they want
- **Learn** — searches "iPhone 13 vs 14 difference" — exploring, not ready to buy
- **Investigate** — searches "iPhone 13 refurbished reliable sellers reviews" — deep research before committing

**Fraud signal:** Fraudulent buyer skips Learn and Investigate entirely → straight to Lookup → immediate purchase → immediate dispute/chargeback. No exploration phase = behavioral red flag.

---

## Q4 — Data Product Canvas

What is it and what does it cover?

**Answer:**
A strategic framework for documenting a data-driven product — what data goes in, what comes out, who uses it, what value it creates, and what feedback loops improve it over time.

**eBay seller risk system as example:**
- **Inputs:** listing data, transaction history, device fingerprint, account age, behavioral signals
- **Checkpoints:** onboarding → listing → selling → transaction → shipment (risk scored at each)
- **Output:** risk score per seller per stage → decision (block / review / allow)
- **Consumers:** Trust & Safety ops, automated enforcement systems
- **Feedback loop:** flagged seller outcomes → retraining model → better future scores

This is a textbook data product. The Tableau dashboard showing the score is just the delivery layer — the Canvas documents the whole system above it.

---

## Q5 — ROLAP and OLAP vs OLTP

**OLAP = Online Analytical Processing**
**OLTP = Online Transaction Processing**

| | OLTP | OLAP |
|---|---|---|
| Purpose | Record transactions | Analyze data |
| Query type | Insert/update single rows fast | Aggregate millions of rows |
| Example | eBay order written to DB | "Fraud losses by country by month" |
| Database | MySQL, PostgreSQL | Exasol, Redshift, BigQuery |

**ROLAP = Relational OLAP** — doing analytical queries on a relational DB using SQL extensions (ROLLUP, CUBE, window functions).

Your Hermes/SparkSQL at eBay = OLAP layer. Your production order DB = OLTP layer.

---

## Bonus — Data Warehouse Comparison

| System | What it is | Key trait |
|---|---|---|
| **Redshift** | AWS columnar data warehouse | AWS ecosystem, standard OLAP |
| **SparkSQL** | SQL on Apache Spark | Distributed processing of data in motion, not just stored data |
| **BigQuery** | Google cloud data warehouse | Serverless, pay-per-query |
| **Exasol** | In-memory columnar DB | Fastest for OLAP — everything in RAM, no disk I/O |

**eBay pipeline in academic terms:**
```
Apollo (raw JSON) → ETL/Spark jobs (Airflow DAGs) → Hermes (clean tables) → SparkSQL queries
     data lake              transform                    data warehouse          analysis
```
This is a Lakehouse architecture. Exasol in this course = the Hermes equivalent — data is already loaded and clean, you just query it.

---

## Action Items (still pending)

- [ ] Resolve Exasol VM issue (email Prof. Löser, wait for response)
- [ ] Form a team for both tasks
- [ ] Choose a company for Task 2
- [ ] Once Exasol works: connect DataGrip on port 8563 and explore AOL/DMOZ/IMDB tables
