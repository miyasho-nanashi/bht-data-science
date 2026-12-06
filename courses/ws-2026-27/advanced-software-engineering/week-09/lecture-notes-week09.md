# Advanced Software Engineering — Week 9
**Date:** 01.12.2026 | **Lecturer:** Prof. Dr. Selcan Ipek-Ugay | **Part II begins**

## Key concepts this week
- OOP: class vs. object, encapsulation, inheritance, polymorphism, modularization
- UML: 7 diagram types; focus on Use Case, Class diagram, Sequence diagram
- Mermaid: diagram-as-code tool (renders in GitHub Markdown)
- SOLID: SRP, OCP, LSP, ISP, DIP — all applied to your OSM Berlin app
- Clean Code: DRY, KISS, YAGNI; names, small functions, no magic numbers

---

## Part II overview

| Date | Topic | Project task |
|------|-------|--------------|
| 01.12. | OOP, UML, SOLID, Clean Code | Read and describe your app structure |
| **08.12.** | TDD + DDD; Event Storming | First domain model — **due Sun 13.12. 23:55** |
| 15.12. | Design Patterns; ungraded trial test | Apply patterns, improve design |
| **22.12.** | **Graded Moodle test (on site)** | Covers all topics so far |
| 29.12. | No lecture (Christmas) | — |
| 05.01. | Quality Assurance | Tests, CI in repo |
| 12.01. | No lecture — prepare submission | Finalise code, tests, docs |
| 19/26.01. | Project presentations (8:00–11:30, sign up for slot) | Present and defend design |

**Grading reminder:** Part I (Dr. Stein) = 50%, Part II = 25% Moodle test + 25% project presentation.

---

## 1. Object-Oriented Programming (OOP)

OOP organises software as a collection of cooperating objects. Each object bundles data (attributes) and behaviour (methods).

### Class vs. Object
- **Class** = blueprint / template
- **Object** = concrete instance of a class

```python
class Car:
    def __init__(self, brand: str, model: str, year: int):
        self.brand = brand
        self.model = model
        self.year = year

tesla = Car("Tesla", "Model 3", 2023)   # object 1
bmw   = Car("BMW",   "X5",      2022)   # object 2
```

**In your OSM app:** `PointOfInterest`, `Area`, `Indicator` are all classes. Each loaded toilet in Berlin is an object (instance) of `PointOfInterest`.

### Encapsulation
Hide internal data behind getter/setter methods — callers can't corrupt internal state.

```python
class Vehicle:
    def __init__(self, brand: str, model: str):
        self.__brand = brand   # __ = private
        self.__model = model

    def get_brand(self) -> str:
        return self.__brand

    def set_brand(self, brand: str) -> None:
        self.__brand = brand
```

Why it matters for risk/fraud: an `Account` class might have `__risk_score` as private so only the scoring engine can update it — external callers can read it via `get_risk_score()` but can't set it directly.

### Inheritance ("is-a" relationship)
Subclasses inherit from a parent class using `super().__init__()` to chain constructors.

```python
class Car(Vehicle):
    def __init__(self, brand: str, model: str, num_doors: int):
        super().__init__(brand, model)   # call parent
        self.__num_doors = num_doors

class Truck(Vehicle):
    def __init__(self, brand: str, model: str, cargo_capacity: float):
        super().__init__(brand, model)
        self.__cargo_capacity = cargo_capacity
```

`Car` is-a `Vehicle`, `Truck` is-a `Vehicle`. Both inherit `brand`/`model` without re-implementing.

### Polymorphism (method overriding)
Different classes implement the same method in different ways. The caller doesn't need to know which.

```python
class Vehicle:
    def start_engine(self): return "Generic start"

class Car(Vehicle):
    def start_engine(self): return "Car engine purrs quietly"

class Truck(Vehicle):
    def start_engine(self): return "Truck engine rumbles loudly"

vehicles = [Car(), Truck()]
for v in vehicles:
    print(v.start_engine())   # calls each class's own version
```

**In your OSM app:** `Count`, `PerKm2`, and `PerTenThousandResidents` all implement `value(area)` differently — the map code just calls `ind.value(area)` without caring which one.

### Modularization
Split code into logical modules/files. Benefits: maintainability, reuse, testability, easier collaboration.

**In your OSM app:** `core/methods.py` (data), `core/chat.py` (LLM), `config.py` (settings), `app.py` (Streamlit UI).

---

## 2. OOP applied to your OSM project

The professor wants you to think about how your app maps to OOP. Here's the template they showed:

| In reality | Class | Attributes | Behaviour |
|---|---|---|---|
| A point on the map | `PointOfInterest` | `osm_id, name, lat, lon` | (immutable data) |
| A district or PLZ area | `Area` | `key, residents, area_km2` | `add(poi), count` |
| A way to measure | `Indicator` (abstract) | — | `value(area)` |
| Count, per km², per 10k | `Count, PerKm2, PerTenThousandResidents` | e.g. `MIN_RESIDENTS` | `value(area)` each their own way |

**Question to answer for your project:** where does your app already use objects like these, and where is it using plain functions, DataFrames, and global variables instead?

---

## 3. UML (Unified Modeling Language)

UML is a standardised visual language for describing software systems. Created in the 1990s ("Three Amigos": Booch, Rumbaugh, Jacobson). Current standard: 2.5.1.

Two families of diagrams:
- **Behaviour diagrams** — dynamic aspects (what happens): Use Case, Activity, State, Sequence
- **Structure diagrams** — static aspects (what exists): Class, Component, Deployment, Object

### Which diagram for which question?

| Diagram | Question it answers | OSM project example |
|---|---|---|
| **Use Case** | Who uses the system and for what? | Analyst selects source, views map |
| **Class** | Which things exist and how are they related? | Area, PointOfInterest, Indicator |
| **Sequence** | Who talks to whom, in which order? | From indicator selection to map display |
| Activity | Which steps does a process have? | Download → clean → aggregate OSM data |
| State | Which states does an object have? | App: loading / ready / error |
| Component/Deployment | How is it split and where does it run? | Streamlit app + data folder + cloud |

**Today's focus: Use Case, Class, Sequence.**

### Use Case diagram — OSM Berlin app

Actors: **Analyst** (the user) and **OSM/Overpass** (external data source).

```
[OSM Berlin App]
  (Select data source)   <-- Analyst
  (Choose indicator)     <-- Analyst
  (View map)             <-- Analyst
  (Filter by category)   <-- Analyst
  (Ask chatbot)          <-- Analyst
  (Load OSM data)        <-- OSM/Overpass
```

Ovals = use cases, stick figures = actors, rectangle = system boundary.

### Class diagram — from Python to UML

Three compartments: **Name** / **Attributes** / **Operations**

Visibility prefixes:
- `+` public
- `−` private (Python convention: `_name` or `__name`)
- `#` protected

```
+---------------------------+
|          Area             |  ← Name
+---------------------------+
| + key: str                |
| + residents: int          |  ← Attributes
| + area_km2: float         |
| − _points: list[POI]      |
+---------------------------+
| + add(poi: POI): None     |  ← Operations
| + count: int              |
+---------------------------+
```

Abstract class: name in italics or `«abstract»` stereotype.

### Class diagram relationships

| Relationship | UML | Meaning | OSM example |
|---|---|---|---|
| Association | solid line | knows / uses | Area ↔ PointOfInterest |
| Aggregation | hollow diamond | whole-part, parts survive | Report holds Areas |
| Composition | filled diamond | whole-part, parts die with whole | Area contains its points |
| Inheritance | hollow triangle | is-a | `class Count(Indicator)` |
| Realization | dashed + hollow triangle | implements interface | `FakeClient` → `LLMClient` |
| Dependency | dashed arrow | uses temporarily | `Indicator.value(area)` |

### OSM class diagram (excerpt)

```
«abstract»
Indicator
  + value(area): float | None
       ▲
   ┌───┴───┐
Count  PerKm2  PerTenThousandResidents
                              ...uses...→  Area
                                              ◆ 1
                                              | 0..*
                                        PointOfInterest
```

### Sequence diagram — from selection to map

Shows the order of calls between participants (lifelines).

```
User → Streamlit UI: select source + indicator
Streamlit UI → DataSource: load(source)
DataSource → Streamlit UI: areas
Streamlit UI → Indicator: value(area) for each area
Indicator → Streamlit UI: values
Streamlit UI → MapBuilder: build_map(areas, values)
MapBuilder → Streamlit UI: map
Streamlit UI → User: show map
```

Solid arrows = calls, dashed arrows = returns.

### Mermaid: diagram as code

Write diagrams in text, committed to the repo, rendered by GitHub:

````markdown
```mermaid
classDiagram
    class Area {
        +str key
        +int residents
        +add(poi)
        +count() int
    }
    class PointOfInterest {
        +int osm_id
        +str name
    }
    Area "1" *-- "*" PointOfInterest : contains
    Indicator <|-- Count
    Indicator <|-- PerKm2
    Indicator ..> Area : uses
```
````

**GenAI tip:** You can ask an LLM to generate a Mermaid diagram, but always check for invented classes or wrong arrow directions.

---

## 4. SOLID Principles

Five principles for maintainable OOP design. Acronym: **S**ingle Responsibility, **O**pen/Closed, **L**iskov Substitution, **I**nterface Segregation, **D**ependency Inversion.

### S — Single Responsibility Principle (SRP)
**One class, one reason to change.**

Smell in OSM app: a single function that does UI, data loading, and computation all at once.
Fix: separate into distinct classes/modules: UI, data access, indicator logic.

```python
# Bad: CarEngine handles both engine AND fuel
class Car:
    def start(self): ...
    def fill_tank(self): ...   # unrelated concern!

# Good: separate responsibilities
class CarEngine:
    def start(self): pass
    def stop(self): pass

class FuelSystem:
    def fill_tank(self, amount: float): pass
    def get_fuel_level(self) -> float: pass
```

### O — Open/Closed Principle (OCP)
**Open for extension, closed for modification.** Add new behaviour without touching existing code.

```python
# Bad: every new indicator means editing this function
def compute(kind, area):
    if kind == "count":
        return area.count
    elif kind == "km2":
        return area.count / area.area_km2
    elif kind == "per10k":
        return area.count / area.residents * 10_000
    # adding a 4th means editing here

# Good: new indicator = new class, old code unchanged
from abc import ABC, abstractmethod

class Indicator(ABC):
    @abstractmethod
    def value(self, area): ...

class Count(Indicator):
    def value(self, area): return float(area.count)

class PerKm2(Indicator):
    def value(self, area): return area.count / area.area_km2

# Adding PerCapita: just write a new class. Touch nothing.
def compute(ind: Indicator, area):
    return ind.value(area)
```

### L — Liskov Substitution Principle (LSP)
**Subclasses must honour the same contract as the base class.** Callers shouldn't need to know which subclass they have.

```python
class PerTenThousandResidents(Indicator):
    MIN_RESIDENTS = 500

    def value(self, area) -> float | None:
        # contract: returns float, or None when not meaningful
        if area.residents < self.MIN_RESIDENTS:
            return None
        return area.count / area.residents * 10_000

# caller handles the contract for ALL indicators uniformly
values = {a.key: ind.value(a) for a in areas}
valid  = {k: v for k, v in values.items() if v is not None}
```

A bad subclass would raise an exception instead of returning `None` — that breaks every caller.

### I — Interface Segregation Principle (ISP)
**Small, focused interfaces.** Don't force a class to implement methods it doesn't need.

The chatbot only needs `ask(prompt: str) -> str`. Don't make it depend on the whole data loading layer.

```python
from typing import Protocol

class LLMClient(Protocol):
    def ask(self, prompt: str) -> str: ...
```

### D — Dependency Inversion Principle (DIP)
**High-level logic depends on abstractions, not concrete implementations.** Pass the concrete object in (dependency injection).

```python
class LLMClient(Protocol):
    def ask(self, prompt: str) -> str: ...

def answer(question: str, summary: str, client: LLMClient) -> str:
    return client.ask(f"Data: {summary}\nQuestion: {question}")

# Production: OpenAIClient()
# Tests: FakeClient — no network, no API key needed
class FakeClient:
    def ask(self, prompt: str) -> str:
        return "Mitte has the most pharmacies."

def test_answer():
    result = answer("Which district?", "...", FakeClient())
    assert "Mitte" in result
```

---

## 5. Clean Coding

**Code is read far more often than it is written.** Goal: simple, readable, easy to change.

**Boy Scout Rule:** leave the code a little cleaner than you found it. Small improvements, not big rewrites.

### Habits of clean code
- Meaningful names (no `a`, `p`, `tmp`)
- Small functions that do one thing
- No magic numbers → named constants
- Few parameters, no hidden side effects
- Comments explain **WHY**, not WHAT
- Consistent formatting (let tools like `ruff` do it)

### Before / after example

```python
# Before — what does this do?
def calc(a, p):
    if p >= 500:
        return a / p * 10000
    else:
        return None

# After — self-documenting
MIN_RESIDENTS = 500
PER = 10_000

def per_10k_residents(count: int, residents: int) -> float | None:
    """Objects per 10,000 residents; None if area is too small."""
    if residents < MIN_RESIDENTS:
        return None
    return count / residents * PER
```

### DRY, KISS, YAGNI

| Principle | Stands for | Rule |
|---|---|---|
| DRY | Don't Repeat Yourself | One piece of knowledge, one place. Copy-paste = warning sign. |
| KISS | Keep It Simple | The simplest design that works. Clever one-liners are hard to debug. |
| YAGNI | You Aren't Gonna Need It | Build for today's requirement. Refactor when a real need appears. |

---

## 6. Connections to other courses

- **Statistical Computing / Python for DS:** you already write functions — OOP is just wrapping data + functions together
- **DSP Week 3 (correlation):** when you model `Dataset` with `.mean()` and `.cov()` as methods, that's OOP
- **Industry context:** at eBay, the seller risk pipeline has `RiskModel`, `Feature`, `Account` classes — SOLID kept the codebase extensible when new signals were added without touching old scoring logic

---

## 7. What to do before next session (08.12.)

1. Read your app's code and answer the OOP question from slide 20: where are you already using objects, and where are you using plain functions / DataFrames / global variables?
2. Start thinking about the **domain model** (DDD) — that's the Dec 8 topic. A domain model names the key "things" in your problem and their relationships. For your app: `Toilet`, `District`, `AccessFilter`, ...
3. **Due Sun 13.12. 23:55:** Upload the first domain model to Moodle after the Dec 8 lecture.
4. Trial test on 15.12. (ungraded). **Graded test on 22.12.** (on site) covers everything from Part II so far.
