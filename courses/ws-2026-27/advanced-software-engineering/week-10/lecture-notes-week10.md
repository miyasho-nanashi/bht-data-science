# Advanced Software Engineering — Week 10
**Date:** 08.12.2026 | **Lecturer:** Prof. Dr. Selcan Ipek-Ugay | **Topics: TDD + DDD**

## Key concepts this week
- **TDD:** write the test first, then minimal code, then refactor — Red-Green-Refactor cycle
- **pytest:** `assert`, `@pytest.mark.parametrize`, `pytest.raises`, `pytest.ini` for path
- **Four test types:** happy path, edge cases, error scenarios, domain rules
- **DDD:** ubiquitous language keeps business and code in sync; model is the heart of the app
- **Event Storming:** team workshop on a timeline — events, commands, actors, hotspots
- **Bounded contexts:** `data_acquisition`, `geo_analysis`, `visualization`, `assistant` — one package each
- **DDD building blocks:** Entity, Value object, Aggregate, Repository, Domain service, Domain event
- **Layers:** domain → application → infrastructure → UI; dependencies point inward
- **Assignment due:** Sunday 13.12. 23:55 — Event Storming + priorities + UML diagrams + repo structure (one PDF per team)

---

## 1. Why Test?

### The developer dilemma
Developer A is asked to validate emails and writes:
```python
def validate_email(email):
    return '@' in email and '.' in email
```
A week later: "test@" and "@test." both pass. Bugs in production.

Developer B writes the tests *first*, thinking through edge cases before coding. No surprises.

**Key insight:** bugs found early cost x1 to fix. Found in production: x1000. Tests are not overhead — they are the cheapest insurance in a project.

**Why testing matters:**
- Early error detection
- Tests are living documentation of expected behaviour
- Confidence to refactor without breaking things
- Better maintainability

### Test classification (focus: Unit Tests)
Unit tests check individual methods/classes in isolation — no UI, no network, no files.

| Level | Scope | Written by |
|---|---|---|
| **Unit Tests** | Method, Class | Developer |
| Component | Class, Package | Developer |
| Integration | Subsystem | Developer |
| System | Complete System | Tester |
| Acceptance | Application | PM/Client |

---

## 2. pytest in five minutes

**Install:** `pip install pytest`

**Conventions:**
- Files named `test_*.py`
- Functions named `test_*`
- Plain `assert` — no special assertion methods needed

```python
import pytest
from osm_berlin.geo_analysis.domain.indicators import per_10k_residents

@pytest.mark.parametrize("count, residents, expected", [
    (50, 10_000, 50.0),
    (0,  10_000,  0.0),
    (3,    499, None),   # too few residents
    (3,    500, 60.0),   # boundary value: exactly 500
])
def test_per_10k(count, residents, expected):
    assert per_10k_residents(count, residents) == expected
```

**Run:** `pytest` from project root.

**ModuleNotFoundError fix:** create `pytest.ini` in project root:
```ini
[pytest]
pythonpath = .
```

---

## 3. TDD — Red-Green-Refactor

TDD reverses the classic order: **test first, code second**.

```
Red → Green → Refactor → (next cycle)
```

### RED: write a failing test
The function doesn't exist yet. `pytest` must fail.
```python
# tests/geo_analysis/domain/test_indicators.py
from osm_berlin.geo_analysis.domain.indicators import per_10k_residents

def test_basic():
    assert per_10k_residents(count=50, residents=10_000) == 50.0

# $ pytest → ModuleNotFoundError → RED
```
Why red first? Proves the test *can* fail. Forces you to design the interface before implementing it.

### GREEN: minimal code to pass
```python
# osm_berlin/geo_analysis/domain/indicators.py  (Cycle 1)
def per_10k_residents(count, residents):
    return count / residents * 10_000   # GREEN — just enough

# Cycle 2: new test first (domain rule: < 500 residents → None)
def test_too_few_residents_gives_none():
    assert per_10k_residents(count=3, residents=100) is None
# RED: returns 300.0, not None

# Cycle 2: then update the function
def per_10k_residents(count, residents):
    if residents < 500:
        return None
    return count / residents * 10_000   # GREEN
```

### REFACTOR: clean up safely
Tests are green → safe to improve:
```python
MIN_RESIDENTS = 500
PER = 10_000

def per_10k_residents(count: int, residents: int) -> float | None:
    """Objects per 10,000 residents; None if area is too small."""
    if count < 0:
        raise ValueError("count must not be negative")
    if residents < MIN_RESIDENTS:
        return None
    return count / residents * PER

def test_negative_count_raises():
    with pytest.raises(ValueError):
        per_10k_residents(count=-1, residents=10_000)
# $ pytest → 7 passed  GREEN
```

---

## 4. What to test: four kinds of test cases

| Kind | What it covers | OSM example |
|---|---|---|
| **Happy path** | Main success scenario | `filter_category(df, "cuisine", "pizza")` returns pizza rows |
| **Edge cases** | Boundaries, special values | Exactly 500 residents; empty DataFrame; area with 0 objects |
| **Error scenarios** | Invalid input | Negative count; unknown data source; postal code "1011" |
| **Domain rules** | Business constraints | < 500 residents → `None`; point outside Berlin not counted |

**Test structure:** Arrange → Act → Assert
**Test naming:** `test_<what>_<condition>_<expected>`

### Tests for existing code (your OSM app already exists)
1. **Characterization tests** — pin down current behaviour with small fixed inputs
2. **New features** — test first (Red-Green-Refactor)
3. **Refactor** — green tests are your safety net

```python
# tests/test_filter.py  (testing existing code from Part I)
import pandas as pd
from core.methods import filter_category, category_options

def make():
    return pd.DataFrame({"name": ["A", "B", "C"],
                         "cuisine": ["italian;pizza", "greek", None]})

def test_filter_category_matches_multi_values():
    result = filter_category(make(), "cuisine", "pizza")
    assert list(result["name"]) == ["A"]

def test_filter_category_all_returns_everything():
    assert len(filter_category(make(), "cuisine", "All")) == 3

def test_category_options_contains_all_values():
    assert set(category_options(make(), "cuisine")) == {"italian", "pizza", "greek"}
```

**Rule:** test pure functions first — no UI, no network, no files. Keep Streamlit and map code thin.

---

## 5. TDD in Scrum
Each sprint (2–4 weeks) contains multiple TDD Red-Green-Refactor cycles, running in parallel with:
- Continuous code review
- Continuous Integration (CI) — automated test runs on every push
- Continuous Deployment (CD) — automated deploy when tests pass

---

## 6. Domain-Driven Design (DDD)

Introduced by **Eric Evans (2003)** in "Domain-Driven Design: Tackling Complexity in the Heart of Software".

**Core idea:** the business domain, not the technology, drives the software design. The model *is* the code.

### Ubiquitous Language (UL)
One shared vocabulary between business people and developers. The same word appears in conversation, diagrams, tests, code, and UI.

| In conversation | In code |
|---|---|
| "user" (generic) | `Analyst` or `Resident` (specific) |
| "data" | `PointOfInterest`, `Area`, `DataSource` |
| "transfer" | `booking`, `order` |

**OSM project ubiquitous language:**

| Term | Meaning | Code name |
|---|---|---|
| Point of interest (POI) | One OSM object (toilet, pharmacy, restaurant) | `PointOfInterest` |
| Area | A PLZ or Bezirk polygon | `Area` |
| Data source | The OSM category chosen in the menu | `DataSource` |
| Category filter | Restricts objects by sub-attribute (cuisine, brand) | `filter_category` |
| Indicator | Measure per area: count, per km², per 10k residents | `Indicator` |
| Quality report | Checks of downloaded data | `QualityReport` |

---

## 7. Event Storming

Workshop format to explore the domain together — sticky notes on a timeline, focus on **what happens**.

**Sticky note colours:**
- 🟠 **Domain event** (past tense): "OSM data downloaded"
- 🔵 **Command**: "Download OSM data"
- 🟡 **Actor**: "Analyst"
- 🟡 **Aggregate**: the object that handles the command
- 🔴 **Hotspot**: open question or risk
- 🟣 **Policy** (when X then Y)

**Steps:**
1. Write all domain events on the timeline (left to right)
2. Add the command before each event + the actor who triggers it
3. Mark hotspots (open questions, risks)
4. Add future events (things you want to build next)
5. Draw a line around notes that belong together → these become bounded contexts

### OSM app Event Storming (excerpt)

**A) Prepare the data (once — developer does this):**
```
Actor:     Team (developer)
Command:   Download OSM data  →  Event: OSM data downloaded  →  Aggregate: DataSource
Command:   Check data quality  →  Event: Quality report created  →  Aggregate: DataSource
Hotspot:   Point outside Berlin? Duplicates?
```

**B) Use the app (every session — analyst does this):**
```
Actor:     Analyst
Command:   Select data source + area unit  →  Event: Points assigned to areas  →  Aggregate: Area
Hotspot:   PLZ without district?
Command:   Choose indicator  →  Event: Indicator calculated  →  Aggregate: Area
Hotspot:   Too few residents: no value?
Command:   Choose map type  →  Event: Map rendered  →  Aggregate: Map view (read model)
```

---

## 8. Bounded Contexts

A bounded context is a part of the app with its own terms and rules. Each becomes **one Python package**.

**OSM app has 4 bounded contexts:**

```
Data acquisition          Geo analysis          Visualization
(OSM download,     →      (assign points,   →   (map types,
 CSV loading,              aggregate,             colour scales,
 quality checks)           indicators)            map rendering)
                                  ↓
                           Assistant (Part I)
                           (LLM chatbot)
```

**Rules:**
- Each context has its own model and language
- Clear interfaces between contexts (what goes in, what comes out)
- One context = one package in the code

---

## 9. DDD Building Blocks

| Building block | Idea | OSM example |
|---|---|---|
| **Entity** | Has an identity, can change over time | `Area` (key), `PointOfInterest` (osm_id), `DataSource` (name) |
| **Value object** | Immutable, defined entirely by its values | `PostalCode`, `Coordinates`, `IndicatorValue` |
| **Aggregate** | Cluster of objects with one root that guards rules | `DataSource` owns its points |
| **Repository** | Hides where objects are stored | `AreaRepository`: CSV in production, in-memory for tests |
| **Domain service** | Logic that belongs to no single entity | Assign points to areas, calculate indicators |
| **Domain event** | Something that happened (past tense) | `OSMDataDownloaded`, `IndicatorCalculated` |

### Value object and Repository in Python

```python
from dataclasses import dataclass
from typing import Protocol

# Value object: frozen, validates itself
@dataclass(frozen=True)
class PostalCode:
    value: str

    def __post_init__(self) -> None:
        if len(self.value) != 5 or not self.value.isdigit():
            raise ValueError(f"Invalid postal code: {self.value!r}")

# Repository: Protocol = contract (DIP from last week!)
class AreaRepository(Protocol):
    def get(self, key: PostalCode) -> "Area | None": ...
    def add(self, area: "Area") -> None: ...

# In-memory implementation for tests (no CSV needed)
class InMemoryAreaRepository:
    def __init__(self) -> None:
        self._areas: dict[PostalCode, "Area"] = {}

    def add(self, area: "Area") -> None:
        self._areas[area.key] = area

    def get(self, key: PostalCode) -> "Area | None":
        return self._areas.get(key)
```

---

## 10. Layers inside each bounded context

| Layer | Job | OSM example | Must NOT |
|---|---|---|---|
| **domain** | Business rules; defines protocols | `Area`, `Indicator`, `AreaRepository` protocol | import Streamlit, Folium; read files |
| **application** | One use case = one user goal | Calculate indicator for a data source | contain business rules |
| **infrastructure** | Talks to outside world; implements domain protocols | OSM download, CSV loading, Folium map, LLM adapter | contain business rules |
| **UI (main.py)** | Streamlit pages; connects the parts | Sidebar, `@st.cache_data` | contain business rules |

**Dependencies point inward:** UI → application → domain. Infrastructure implements domain interfaces.

Pragmatic rule: domain code may use `pandas`/`numpy` for calculations, but no I/O and no UI.

---

## 11. Project structure for your OSM repo

```
osm-berlin/
├── main.py                    # Streamlit UI (as today)
├── config.py, download_osm.py # as today
├── core/                      # Part I code, shrinks over time
├── osm_berlin/                # NEW
│   ├── __init__.py
│   ├── data_acquisition/      # bounded context 1
│   │   ├── __init__.py
│   │   └── domain/
│   │       └── __init__.py
│   ├── geo_analysis/          # bounded context 2
│   │   ├── __init__.py
│   │   └── domain/
│   │       ├── __init__.py
│   │       ├── indicators.py  # per_10k_residents lives here
│   │       └── filters.py     # filter_category lives here
│   ├── visualization/         # bounded context 3
│   │   └── __init__.py
│   └── shared/                # tiny helpers: timer, config
│       └── __init__.py
├── tests/                     # mirrors osm_berlin/
│   └── geo_analysis/domain/
│       ├── test_indicators.py
│       └── test_filters.py
├── docs/                      # Event Storming, diagrams, glossary
├── pytest.ini
├── datasets/
├── requirements.txt
└── README.md
```

---

## 12. Assignment due Sunday 13.12. 23:55

**One PDF per team, uploaded to Moodle.** Must include:

| Step | What to submit |
|---|---|
| **Step 1** | Screenshot of Event Storming board + context map + glossary (6–10 terms) |
| **Step 2** | 2–3 user stories: "As an analyst, I want X so that Y." + reason for each |
| **Step 3** | Use case diagram, class diagram, sequence diagram (Mermaid or draw.io is fine) |
| **Step 4** | Screenshots: new folder structure in repo, `pytest` passing, updated README |

**git workflow for Step 4:**
```bash
git checkout -b restructure
# create folders, add __init__.py files, move 1-2 functions, write test
git add .
git commit -m "Add bounded context structure and first test"
git push -u origin restructure
# → open Pull Request → merge into main
```

---

## 13. Connections

- **Week 9 (OOP/SOLID/Clean Code):** DDD layers = what SOLID was pushing you toward. DIP = your domain defines a Protocol; infrastructure implements it. SRP = one layer, one concern.
- **Python for DS:** `@dataclass(frozen=True)` is from the standard library — same syntax as in Python for DS.
- **Industry context:** at eBay, the risk pipeline uses exactly this pattern. `RiskModel` is in the domain layer (pure logic), `FeatureRepository` is a protocol, and the infrastructure layer connects to Hive. The domain layer has tests that run in seconds with no database — fast enough to run on every code review.
