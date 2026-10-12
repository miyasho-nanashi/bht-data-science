# Business Intelligence — Week 2 Lecture Notes
**Topic:** Data Warehouse, ETL & Data Integration  
**Lecturer:** Prof. Dr. habil. Alexander Löser  
**Institution:** BHT Berlin, WS 2026/27  
**Date:** Oct 12, 2026

---

## 1. What Is a Data Warehouse?

A **Data Warehouse (DWH)** collects and integrates data from many heterogeneous sources (CRM, ERP, web logs, external feeds) into a single, consistent store optimized for analytical queries.

### Inmon's 1996 Definition — 4 Pillars

| Pillar | Meaning |
|---|---|
| **Subject-Oriented** | Organized around a business topic (Sales, Finance), not around an application |
| **Integrated** | One consistent representation across all sources (same currency, date format, product ID) |
| **Non-Volatile** | Data written once, never altered; history preserved indefinitely |
| **Time-Variant** | Stores historical snapshots — "what was revenue in Q3 2022?" is answerable |

---

## 2. OLTP vs. OLAP

| Property | OLTP (operational) | OLAP (analytical) |
|---|---|---|
| Operations | INSERT / UPDATE / DELETE | SELECT + aggregates |
| Data per query | Few rows | Mega- to gigabytes |
| Response time | Milliseconds | Seconds to minutes |
| Users | Clerks, applications | Analysts, management |
| Failure impact | Costs millions (lost sales) | Delay, not loss |

**Modern blur:** Exasol, SAP HANA, MonetDB — in-memory column-store DBs that handle both OLTP and OLAP with no latency gap. This course uses Exasol.

---

## 3. The Data Cube

A multidimensional model for organizing DWH data.

- **Dimension** — an axis of analysis: Time, Product, Region
- **Measure** — the numeric value in each cell: Revenue, Units Sold
- **Grain** — finest level of detail (e.g. one row per day per product per store)
- **Fact Table** — one row per business event; foreign keys to dimensions + measures
- **Dimension Table** — one row per entity; describes a dimension

### Cube Operations

| Operation | Description |
|---|---|
| Roll-Up | Aggregate to coarser level (days → months → years) |
| Drill-Down | Go to finer detail (year → quarter → month → day) |
| Slice | Fix one dimension to a single value (show only Q3) |
| Dice | Filter on multiple dimensions (Q3 + Germany + Electronics) |
| Pivot | Rotate the cube — swap which dimension is rows vs columns |

---

## 4. Star, Snowflake & FullFact Schemas

Three ways to organize the same cube in a relational DB.

### Snowflake Schema
Dimension tables fully **normalized** — e.g. Time splits into Day → Month → Year tables.  
**Joins needed:** 6+ | **Storage:** Smallest | **Speed:** Slowest

### Star Schema ★ (most common)
Each dimension **denormalized** into one flat table.  
**Joins needed:** 3 | **Storage:** Medium | **Speed:** Fast

### FullFact Schema
All dimension keys at every granularity stored **directly in the fact table**.  
**Joins needed:** 1–3 | **Storage:** Largest | **Speed:** Fastest

| Schema | Joins | Storage | Query speed |
|---|---|---|---|
| Snowflake | Many (6+) | Smallest | Slowest |
| Star | Moderate (3) | Medium | Fast |
| FullFact | Few (1–3) | Largest | Fastest |

---

## 5. DWH Architecture

```
Sources (CRM, ERP, Logs, External)
    │
    ▼
Staging Area  ←→  DWH Manager
    │                  │
    ▼                  ▼
  Cube (Exasol)   Metadata Catalog
    │
    ▼
Data Marts / Materialized Views
    │
    ▼
Analysis Tools (Reports, Dashboards, ML)
```

| Component | Role |
|---|---|
| **Staging Area** | Temporary buffer; raw extracts land here; ETL happens here |
| **Cube** | Core DWH database (Exasol); stores finest-grain historical data; write-once |
| **Data Marts** | Pre-aggregated topic-specific subsets for specific teams |
| **Metadata Catalog** | Records meaning and lineage of every field — enables traceability |
| **DWH Manager** | Orchestrates, schedules, and monitors ETL jobs |

---

## 6. The ETL Process

**Extract → Transform → Load**

### Extract
- Pull data from sources into staging area
- Triggered: periodically, event-driven, or on-demand
- Full snapshot or incremental delta
- Log every extraction timestamp

### Transform
- **Cleanse** — fix nulls, wrong types, out-of-range values
- **Integrate** — unify schemas across sources
- **Homogenize** — same currency, date format, country codes
- **De-duplicate** — resolve multiple records for same real-world entity

### Load
- **Online load** — DWH stays up; data appended incrementally
- **Offline load** — maintenance window; bulk load; faster but causes downtime

**ELT vs ETL:** Modern cloud DWHs (Snowflake, BigQuery) do **ELT** — load raw data first, transform inside the DWH using SQL. Traditional ETL transforms before loading.

---

## 7. Source Heterogeneities (6 types — exam!)

| Type | Example |
|---|---|
| **Technical** | Source A = XML, Source B = CSV, Source C = REST API |
| **Logical** | "Customer" vs "Client" vs "Buyer" — same concept, different names |
| **Syntactical** | Date as YYYY-MM-DD vs MM/DD/YYYY vs Unix epoch |
| **Availability** | Source A = nightly batch; Source B = real-time; Source C = offline weekends |
| **Quality** | 5% nulls, duplicates, stale data, incorrect values; data freshness varies |
| **Legal / Privacy** | GDPR: some columns can't be centralized; retention periods differ |

### Object Resolution & De-duplication

Same real-world entity across sources:
- "Alexander Löser" / "Alexander Stephan Loeser" / "Prof. Loeser" → same person
- "Berlin" / "Berlin, DE" / "10115" → same city

ETL must resolve to a single canonical record using matching heuristics.

---

## 8. Exam Checkpoint Questions (from slides)

1. **Name 3 DWH application areas:**  
   → Business analytics, ad campaign management, scientific data (climate research)

2. **Name 6 source heterogeneity types:**  
   → Technical, Logical, Syntactical, Availability, Quality, Legal/Privacy

3. **ETL vs ELT?**  
   → ETL transforms before loading; ELT loads raw data first, then transforms inside the DWH using SQL

4. **Inmon's 4 pillars?**  
   → Subject-Oriented, Integrated, Non-Volatile, Time-Variant
