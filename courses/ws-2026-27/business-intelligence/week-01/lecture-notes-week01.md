# Business Intelligence — Week 1 Lecture Notes
**Course:** Business Intelligence, 1st Semester Data Science Master
**Instructor:** Prof. Dr. habil. Alexander Löser
**Institution:** Berlin University of Applied Sciences (BHT)
**Semester:** WS 2026/27

---

## Course Overview

Two major tasks over the semester, each worth 50 points:

- **Task 1:** ROLAP/SQL analysis of 2006 AOL search logs → team presentation (15 min)
- **Task 2:** Data Product Canvas analysis of a real platform company → team presentation (15 min)

Strong emphasis on **team building**, **GenAI-assisted work**, and getting things done fast.

---

## Technical Setup

### Database
- **Exasol** — in-memory columnar RDBMS (OLAP-focused)
- Distributed as `vm_exasol_community.ova` (VirtualBox, x86-64)
- Connects on port **8563**

### Client
- **DataGrip** — SQL client, connects to Exasol via JDBC on port 8563

### Apple Silicon Note
- VirtualBox OVA is x86-64; ARM64 Macs cannot run it natively
- UTM/QEMU emulation: Ubuntu boots but Exasol DB fails to start (data volume stays locked)
- **Pending:** Instructor response on remote server access or ARM-compatible image

---

## Task 1: Insights about Events from Fellows in 2006 (50 pts)

### Dataset
- **AOL query logs:** >36 million queries from mostly US users, March–June 2006
  - Columns: UserID, Query, QueryTime, ItemRank (0 = no click), ClickURL
  - Google provided the search technology at the time
- **DMOZ:** hundreds of thousands of open directory categories
- **IMDB:** movies and actors data
- All pre-loaded in Exasol

### Search Behavior Model (Figure 1)
Searchers follow three broad stages:
1. **Lookup** — find a known item
2. **Learn** — explore a topic
3. **Investigate** — deep research

Each stage contains events: typing a query, browsing results, refining, clicking, staying/leaving a page.

### Subtasks
1. Define 5+ interesting analysis questions (not all may be answerable)
2. Import one additional external data source (ETL via JDBC; check legal issues)
3. Write 5+ SQL/OLAP queries using: `CUBE`, `ROLLUP`, `PARTITION BY`, `GROUPING SETS`, window functions (`PRECEDING`, `CURRENT ROW`, etc.)
4. Visualize results as charts
5. 1–2 slides on GenAI tool usage: what worked, what failed (with examples)
6. 15-min presentation: analysis goal, datasets, cool queries + insights, schema, workload
7. Appendix: ROLAP query screenshots + table/schema screenshots
8. Upload to Moodle as `<your name>.pdf/.ppt`

### Topic Inspiration (from past years)
- Impact of Oscars 2006 on actor search traffic
- Popularity of online retailers, social media, car brands, sports teams
- H5N1 bird flu, hurricanes, airplane crashes
- Iran war: troop events vs. news query correlation
- **Prof. especially interested in:** user session analysis — how users search, when they abandon, typical intentions/journeys

### Useful External Data Sources
- https://query.wikidata.org
- https://archive.org

### Evaluation (50 pts)
- Novelty / wow-factor
- Data import and cleansing effort
- Variety and soundness of SQL/OLAP queries
- Analytical insights
- Talk and slides quality
- Optional bonus: AI applied to data (e.g., classifying search intent, session analysis)

---

## Task 2: Data Product Canvas (50 pts)

### Platform Choices (pick one company, one data product)
- Idealo.de, Immoscout.de, DuoLingo.com, Mobile.de, Babbel.com, Zalando.de
- AI platform companies: OpenAI, Anthropic, Poolside, etc.
- Own suggestion: email Prof. Löser first

### Subtasks
1. Introduce the company (size, revenue, founding, location, ownership)
2. Select and explain one data product/service + business model
3. Fill out the **Data Product Canvas** (use Miro or similar)
   - Reference: https://medium.com/@leandroscarvalho/data-product-canvas-a-practical-framework-for-building-high-performance-data-products-7a1717f79f0
4. Estimate potential feedback loops that could enhance the product
5. (see 4)
6. 1–2 slides on GenAI tool usage: successes and failures

### Evaluation (50 pts)
1. Company presentation
2. Data product/service presentation
3. Business model
4. Data Product Canvas
5. Market and scaling analysis (use credible sources + AI)
6. Credible references

---

## Key Literature
1. Greg Pass, Abdur Chowdhury, Cayley Torgeson: *A picture of search.* Infoscale 2006
2. Wikipedia: AOL search data leak
3. Daniel E. Rose, Danny Levinson: *Understanding user goals in web search.* WWW 2004
4. David J. Brenes et al.: *Stratified analysis of AOL query log.* Inf. Sci. 179(12): 1844–1858 (2009)
5. G. Marchionini: *Exploratory search: from searching to understanding.* CACM, 49:41–46, 2006
6. Internet Archive: http://archive.org/web/web.php
7. Alexander Osterwalder: *Business Model Canvas*
8. Halevy, Norvig, Pereira: *The Unreasonable Effectiveness of Data.* IEEE Intelligent Systems 2009

---

## Action Items
- [ ] Form a team
- [ ] Gain Exasol access (resolve VM issue or get remote server credentials)
- [ ] Connect DataGrip to Exasol (port 8563)
- [ ] Explore the AOL, DMOZ, and IMDB tables
- [ ] Define 5 analysis questions as a team
- [ ] Choose a company for Task 2 and email Prof. if it's not on the list
