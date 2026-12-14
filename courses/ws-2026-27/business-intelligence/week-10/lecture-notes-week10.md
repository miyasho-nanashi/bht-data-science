# Business Intelligence — Week 10: Platform Economy

**Course:** Business Intelligence  
**Week:** 10 (Dec 7, 2026)  
**Lecturer:** Prof. Alexander Löser  

---

## Key Concepts This Week

- Three business models: Value Chain, Value Network, Value Shop
- Platform feedback loops and network effects
- Price elasticity of data products
- Complements strategy (iPhone model)
- IoT platform ecosystem and real-world examples
- Data product vision: value chain analysis + matching functions
- MVP lifecycle: Collect → Store → Integrate → Aggregate → Predict → Visualize → Act
- ML task types and evaluation metrics (Precision, Recall)
- DS team structure and investment horizons

---

## 1. Platform Economy Models

### Value Chain
Linear transfer of product from supplier to customer. Classic manufacturing / retail.

- Example: Krohne (instruments manufacturer) → distributors → customers
- Example: Coca Cola → bottlers → supermarkets → consumers

**Key property:** Value flows in one direction. Each party in the chain has one upstream and one downstream partner.

### Value Network
Multi-sided matching platform. The platform doesn't own the product — it connects suppliers and customers.

- Example: **Amazon Marketplace** — connects 3rd-party sellers with buyers
- Example: **eBay** — connects buyer and seller (you know this one well)
- Example: **AirBnB** — connects property owners with travelers

**Key insight:** AirBnB underprices hotels, Uber underprices personal cars — not by owning cheaper assets, but by mobilizing idle assets other people own. The platform is the matching layer.

**Network Effects:** The more users join, the more valuable the platform becomes to all users. This creates winner-take-all dynamics — late entrants struggle to displace incumbents.

**Scalability:** Platforms scale without proportional cost increases. eBay adding its millionth seller costs almost nothing marginal.

### Value Shop
Problem-solving model — you bring a problem, they solve it using their infrastructure, tools, and expertise.

- Example: **Amazon AWS** — provides compute/storage/AI as infrastructure, platform, software, or data as-a-service
- Hierarchy: Infrastructure-as-a-Service (IaaS) → Platform-as-a-Service (PaaS) → Software-as-a-Service (SaaS) → Data-as-a-Service (DaaS)

---

## 2. Data Feedback Loops

```
More Data → Better Analytics → Better Products → More Customers → More Data
```

This is the platform flywheel. Once spinning, it's hard to stop — and hard for competitors to replicate without the initial data asset.

**AWS Data Flywheel Example — Amazon Rekognition:**
- More images labeled → better image recognition model → better product → more enterprise customers using it → more labeled data feedback into the model

**Surveillance Capitalism (Shoshana Zuboff):**
Platforms extract behavioral data from users as a byproduct of service usage. This data is used to predict and influence behavior, often without users' awareness. The business model is prediction product sold to advertisers, not the service itself.

---

## 3. Price Elasticity of Data Products

Normal goods have an elasticity curve: steep drop in quantity demanded as price increases.

**Data products are different:** Their elasticity curve is a "long, low rectangle" — high demand across a wide price range, with a sharp cliff at some point. Data products have:
- Near-zero marginal cost to produce additional copies
- High value to some customers, low value to others
- No "wear out" — a dataset can be sold infinitely

**Implication:** Pricing strategy for data products is fundamentally different from pricing physical goods.

---

## 4. Complements Strategy

A **complement** is a product that becomes more valuable when used together with another product.

- iPhone + App Store — apps make the iPhone more valuable; iPhone users make each app more valuable
- iPhone + Angry Birds — Angry Birds raised iPhone sales; iPhone user base made Angry Birds viable
- Ford + Android/CarPlay + navigation apps — apps make the car platform valuable
- Uber + Foursquare + local shops — Uber delivers to shops that Foursquare users find

**Strategic implication:** If you own a platform, you want as many complements as possible. This is why Apple aggressively courts app developers, and why AWS gives away tools to attract developers who will then use AWS infrastructure.

---

## 5. WEF B2B Platform Ecosystem Roles

The World Economic Forum model identifies four roles in a B2B platform ecosystem:

| Role | Description |
|------|-------------|
| **Orchestrator** | Runs the platform, sets rules, manages relationships |
| **Producers** | Create and offer products/services on the platform |
| **Consumers** | Buy or use the products/services |
| **Infrastructure Suppliers** | Provide the underlying technical/physical infrastructure |

---

## 6. IoT Platform Layers

For industrial IoT specifically, there are five layers:

1. **Infrastructure Providers** — cloud, connectivity (AWS, Azure, Siemens)
2. **IoT Platform Providers** — device management, data ingestion middleware
3. **App/Software Developers** — build applications on top of the platform
4. **Plant/Service Providers** — integrate IoT into their physical operations
5. **Factory Operators** — the end users operating equipment on the floor

**Three strategic options for a company in this ecosystem:**
1. **Become a platform provider** — highest investment, highest defensibility
2. **Become an app/solution provider** — build on others' platforms
3. **Consultancy services** — help others implement IoT solutions

### Real-World IoT Examples

| Company | Use Case | Outcome |
|---------|----------|---------|
| **Relayr** | Elevator compliance monitoring — sensor data for safety/regulatory checks | Predictive maintenance |
| **Axoom / Trumpf** | Machine monitoring in machine tool factories | Predictive maintenance |
| **Konux** | Railway switch health monitoring | Predict failures before they cause delays |
| **C3 IoT** | Oil & gas failure prediction | Avoided unplanned downtime |
| **Kaeser Compressors** | Industrial compressor monitoring | 60% downtime reduction |
| **Sight Machine** | Manufacturing data platform | Real-time plant performance |

---

## 7. Task 2: Data Product Vision

### Step 1 — Map the Value Chain

Before building anything, map the customer's journey. Example: **running gear company**

```
Decision → Purchase → Schedule → Track → Running → Logging → Community
```

Each step is a touchpoint that generates data and creates opportunities for data products.

### Step 2 — Identify Core Entities

Five standard entities in a data product context:

| Entity | Description |
|--------|-------------|
| **Product** | What you sell |
| **Complements** | Products that increase your product's value |
| **Customer** | Who buys / uses |
| **Supplier** | Who provides inputs |
| **Competitors** | Who else is competing for the customer |

### Step 3 — Define Matching Functions

Matching functions are the core logic of your data product. They connect entities to create value.

Examples from the running gear case:
```
CrossSell(Product, Other_Products, Customer)
  → "customers who bought these shoes also need this GPS watch"

Predict_Best_Time_Track(Customer, Schedule, Track, Community)
  → "you're free Saturday, Tiergarten is least crowded at 7am, 3 friends from your group are going"

Match(Adv, Customer)
  → "show this Garmin ad to customers who've been tracking runs for 3+ months"
```

### Step 4 — Identify Feedback Loops

Each matching function feeds back into operations:
- **R&D:** Which features do customers actually use? → inform next product design
- **Marketing:** Which customers respond to which offers? → better targeting
- **Logistics:** Which products are bought together? → proactive bundling / inventory management

### Step 5 — Define Business KPIs

Data products need to map to business outcomes:
- **Revenue** — direct revenue from product, upsell, cross-sell
- **Growth** — customer acquisition, retention, churn reduction
- **Visibility / Customer Perception** — brand, trust, NPS

**Note:** The standard Business Plan Canvas doesn't capture data product specifics well. It's designed for physical/service businesses. For data products you need to explicitly map how data flows, what the matching function is, and how feedback loops close.

---

## 8. Task 3: MVP Design & Implementation

### Build-Measure-Learn Cycle

```
  BUILD
  ↙      ↘
LEARN    MEASURE
  ↖      ↗
```

Build the smallest thing that can be measured, measure whether it works, learn what to do next. Repeat.

### The Data Pipeline

```
Collect → Store → Integrate → Aggregate → Predict → Visualize → Act
```

**Reality check on effort distribution:**

| Step | Effort |
|------|--------|
| Collect + Store + Integrate | 60–90% |
| Predict | ~10% |
| Visualize | 5–10% |
| Act | ~20% |

The model training is the fun part but it's a small fraction of the actual work. Most time goes into cleaning and integrating messy data — this matches what the eBay risk team experiences: data prep dominates before any model can run.

**Deep Learning advantage:** DL can reduce the effort in Integrate/Aggregate/Predict by learning features directly from raw data, skipping manual feature engineering.

### ML Task Types

| Type | Description | eBay/AWS Example |
|------|-------------|-----------------|
| **Monitoring** | Track metrics, detect anomalies | Account takeover detection, GMV spike alerting |
| **Clustering** | Group unlabeled data | Seller risk tiering by behavioral cohort |
| **Classification/Prediction** | Predict a label or score | Seller fraud score, item miscategorization |
| **Sequence-Learning** | Model ordered events over time | Session-level fraud: sequence of actions leading to chargeback |
| **Ensemble** | Combine multiple models | Stack rule-based + ML for final fraud decision |

### Evaluation Metrics

```
Precision = TP / (TP + FP)   → "Of the ones we flagged, how many were actually bad?"
Recall    = TP / (TP + FN)   → "Of all the bad ones, how many did we catch?"
```

**In fraud:** High recall matters (don't miss fraud) but precision matters too (false positives = bad seller experience). Tune the threshold based on the business cost of each error type.

### Setting Baselines

Before building your model, set a baseline from prior art:
- Academic benchmark on the same dataset type
- Previous rule-based system performance
- Human reviewer performance

Your model needs to beat the baseline to justify the investment.

### Iteration Strategy (Fast Forward)

When your model isn't good enough yet:

1. **Prio 1 — More data:** Error analysis first (what errors are you making?), then get more labeled data for those error cases
2. **Prio 2 — Aggressive models:** Try a more powerful model architecture, more features, hyperparameter tuning
3. **Prio 3 — Human in the loop:** Add human review for edge cases the model can't handle confidently

---

## 9. Task 4: Team Setup

### Team Structures

**End-to-End (Product Analytics) Team:**
- Builds new products from scratch
- Rapid prototyping focus
- Composition: Engineering + Product + UX + Web Dev + Data Scientists
- Works together from problem definition to live product

**Decision Sciences Team:**
- Reporting, dashboards, A/B testing
- ETL/BI pipeline work
- More operational than product-building

### Team Scale

One data product team = approximately:
- 1 Data Scientist
- 2 Data Engineers
- 1 Platform Data Engineer
- 1 UX Designer
- 1 Product Manager

That's 6 people for one data product. Smaller than you might expect, but each person is specialized.

### Time Horizons

| Situation | Expected Time to First Results |
|-----------|-------------------------------|
| New org, starting from scratch | ~12 months |
| Novel product, existing infrastructure | ~6 months |
| Reusing existing models for new use case | ~3 months |

### Data Product → KPI Lifecycle

```
Negotiate → Commit → First Results → Final Results → A/B Test → Running
```

A data product isn't done when the model is built — it's done when it's running in A/B test and contributing to the Global KPI that was negotiated at the start.

### Research vs. Applied Science

**Pasteur's Quadrant** distinguishes:
- **Research Science Unit:** Deep, long-horizon research. Not tied to immediate product needs.
- **Data Science Team:** Applied work tied directly to product KPIs.

Both are valuable but serve different functions. Confusing them causes frustration — a researcher asked to do BI work, or a product DS asked to do 2-year research, both end up misaligned.

### Investment Split

Healthy DS investment portfolio:
- **5% Research** (>18 months horizon)
- **15% Strategic** (6–18 months)
- **80% Intermediate** (~6 months, shipping products)

Most of the work is shipping. Research is a small but important hedge for future competitive advantage.

---

## Connections to Other Courses

- **BI previous weeks:** Star schemas and OLAP queries are the reporting layer underneath this week's Decision Sciences team model
- **Data Science Platform:** Collect/Store/Serve architecture is the infrastructure underneath this week's pipeline model
- **Statistical Computing:** A/B testing methodology, precision/recall tradeoffs under uncertainty
- **Python for Data Science:** Collect → Predict → Visualize steps are implemented in Python (pandas, sklearn, plotly)
