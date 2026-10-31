# Python for Data Science — Week 3 Lecture Notes
**Course:** Python for Data Science  
**Lecturer:** Felix Biessmann  
**Date:** Wednesday, October 21, 2026  
**Topic:** Control Flow, Functions, Classes & Iterators

---

## 1. Control Flow

### if / elif / else

```python
x = 5
if x > 10:
    print("big")
elif x > 3:
    print("medium")
else:
    print("small")
```

**Truth value testing** — Python evaluates objects as True or False:
- **Falsy:** `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()`
- **Truthy:** everything else (non-zero, non-empty)

```python
values = []
if values:        # False — empty list is falsy
    print("has data")
else:
    print("empty")
```

**Chained conditions with `and` / `or` / `not`:**
```python
age = 25
if age >= 18 and age < 65:
    print("working age")

if not age > 100:
    print("probably human")
```

**`in` operator:**
```python
"fraud" in ["fraud", "spam", "abuse"]   # True
5 in range(10)                           # True
"x" not in "hello"                       # True
```

---

### for loops

```python
for fruit in ["apple", "banana", "cherry"]:
    print(fruit)
```

**`range(stop)`** — integers from 0 up to (not including) stop:
```python
for i in range(5):          # 0, 1, 2, 3, 4
    print(i)
```

**`range(start, stop, step)`:**
```python
for i in range(0, 10, 2):   # 0, 2, 4, 6, 8
    print(i)

for i in range(10, 0, -1):  # 10, 9, ..., 1  (countdown)
    print(i)
```

**Nested loops:**
```python
for i in range(3):
    for j in range(3):
        print(i, j)
```

**`break`** — exit the loop immediately:
```python
for i in range(10):
    if i == 5:
        break       # stops at 5, never prints 5
    print(i)        # prints 0, 1, 2, 3, 4
```

**`continue`** — skip current iteration, keep looping:
```python
for i in range(10):
    if i % 2 == 0:
        continue    # skip even numbers
    print(i)        # prints 1, 3, 5, 7, 9
```

---

### while loops

```python
i = 0
while i < 5:
    print(i)
    i += 1       # don't forget to increment — or loop runs forever!
```

---

## 2. Functions

### Defining Functions

```python
def add(a, b):
    """Add two numbers and return the sum."""
    return a + b

result = add(3, 4)   # 7
```

**Docstring** — optional first string in the function body. Shown by `function?` in IPython.

### Pass-by-reference behavior

Integers are **immutable** — reassigning inside a function creates a new object, doesn't modify the caller's variable:

```python
def increment(x):
    x = x + 1    # new local object — caller's x unchanged

a = 5
increment(a)
print(a)     # still 5!
```

Lists and dicts **are** mutated if you modify them in-place (`.append()`, etc.).

### Default Arguments

```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Alice")           # Hello, Alice!
greet("Bob", "Hi")       # Hi, Bob!
```

> Default values are evaluated **once at definition time**. Never use a mutable (list, dict) as a default.

### `*args` — variable positional arguments

```python
def multiply(*args):
    result = 1
    for n in args:
        result *= n
    return result

multiply(2, 3, 4)   # 24 — args is a tuple (2, 3, 4)
```

### `**kwargs` — variable keyword arguments

```python
def info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

info(name="Alice", role="seller")
# name: Alice
# role: seller
```

### Lambda functions

Anonymous one-line functions — useful for inline use (sorting, map, filter):

```python
square = lambda x: x ** 2
square(5)   # 25

# Sort sellers by risk score (second element of tuple):
sellers = [("alice", 0.9), ("bob", 0.2), ("carol", 0.7)]
sellers.sort(key=lambda x: x[1])
```

---

## 3. Classes (OOP Basics)

```python
class Dog:
    def __init__(self, name, breed):  # constructor
        self.name = name              # instance attribute
        self.breed = breed

    def bark(self):
        return f"{self.name} says woof!"

    def __repr__(self):               # what IPython shows
        return f"Dog(name={self.name!r}, breed={self.breed!r})"

fido = Dog("Fido", "Labrador")
fido.bark()    # "Fido says woof!"
fido           # Dog(name='Fido', breed='Labrador')
```

Key points:
- `__init__` — constructor, runs automatically when you create an object
- `self` — refers to the instance; must be **first parameter** of every method
- `__repr__` — string representation, shown in REPL/IPython

### Inheritance

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"

class Cat(Animal):          # Cat inherits everything from Animal
    def speak(self):        # overrides parent method
        return f"{self.name} says meow"

cat = Cat("Whiskers")
cat.speak()    # "Whiskers says meow"
```

### `__call__` — make an object callable like a function

```python
class RiskScorer:
    def __init__(self, threshold):
        self.threshold = threshold

    def __call__(self, score):
        return "HIGH" if score > self.threshold else "LOW"

classify = RiskScorer(0.7)
classify(0.9)    # "HIGH"
classify(0.3)    # "LOW"
```

---

## 4. Comprehensions

### List Comprehension

```python
# Basic form: [expression for item in iterable]
squares = [x**2 for x in range(10)]
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# With filter: [expression for item in iterable if condition]
evens = [x for x in range(20) if x % 2 == 0]
# [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]
```

Fraud example:
```python
high_risk = [s for s in sellers if s['risk_score'] > 0.8]
```

### Set Comprehension

```python
unique_lengths = {len(word) for word in ["cat", "dog", "elephant"]}
# {3, 8}
```

### Dict Comprehension

```python
squared = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
```

### Generator Expression

Like list comprehension but **lazy** — computes one value at a time:

```python
gen = (x**2 for x in range(1_000_000))   # uses almost no memory
next(gen)   # 0
next(gen)   # 1
# ... compute on demand
```

---

## 5. Iterators

### iter() and next()

```python
lst = [1, 2, 3]
it = iter(lst)   # create iterator from list
next(it)         # 1
next(it)         # 2
next(it)         # 3
next(it)         # raises StopIteration
```

### Custom Iterator Class

```python
class Squares:
    def __init__(self, start, stop):
        self.start = start
        self.stop = stop

    def __iter__(self):
        return self           # return self because we track state here

    def __next__(self):
        if self.start >= self.stop:
            raise StopIteration
        sq = self.start ** 2
        self.start += 1
        return sq

for sq in Squares(1, 5):
    print(sq)    # 1, 4, 9, 16
```

### Built-in Iterators

**`enumerate`** — get index + value together:
```python
for i, fruit in enumerate(["apple", "banana", "cherry"]):
    print(i, fruit)
# 0 apple
# 1 banana
# 2 cherry
```

**`zip`** — iterate over two sequences in parallel:
```python
names = ["alice", "bob", "carol"]
scores = [0.9, 0.2, 0.7]
for name, score in zip(names, scores):
    print(name, score)
# alice 0.9
# bob 0.2
# carol 0.7
```

**`map`** — apply function to every element (lazy):
```python
list(map(lambda x: x**2, [1, 2, 3, 4]))
# [1, 4, 9, 16]
```

**`filter`** — keep elements where function returns True (lazy):
```python
list(filter(lambda x: x > 2, [1, 2, 3, 4]))
# [3, 4]
```

---

## 6. itertools Module

```python
from itertools import permutations, combinations, product, chain

# All orderings of 2 items from [1,2,3]
list(permutations([1,2,3], 2))
# [(1,2),(1,3),(2,1),(2,3),(3,1),(3,2)]

# All combinations of 2 items (order doesn't matter)
list(combinations([1,2,3], 2))
# [(1,2),(1,3),(2,3)]

# Cartesian product (every combination of elements)
list(product([1,2], ["a","b"]))
# [(1,"a"),(1,"b"),(2,"a"),(2,"b")]

# Chain multiple iterables together
list(chain([1,2], [3,4], [5]))
# [1, 2, 3, 4, 5]

# Flatten a nested list
nested = [[1,2],[3,4],[5]]
list(chain.from_iterable(nested))
# [1, 2, 3, 4, 5]
```

| Function | What it does | Example output |
|---|---|---|
| `permutations(iterable, r)` | All ordered arrangements of r items | `(1,2)` and `(2,1)` both appear |
| `combinations(iterable, r)` | All unordered selections of r items | `(1,2)` only (not `(2,1)`) |
| `product(*iterables)` | Cartesian product (nested loops) | Every pair from two lists |
| `chain(*iterables)` | Flatten / join iterables | One flat sequence |

---

## 7. Generators

A **generator function** uses `yield` instead of `return`. It pauses at each `yield`, resuming when `next()` is called:

```python
def squares(start, stop):
    for n in range(start, stop):
        yield n ** 2          # pause here, return value, resume next time

gen = squares(1, 5)
next(gen)   # 1
next(gen)   # 4
next(gen)   # 9
next(gen)   # 16
next(gen)   # raises StopIteration
```

**Why generators?**
- Memory efficient — don't compute everything upfront
- Ideal for large datasets, streaming data, infinite sequences

**Generator expression** (compact inline syntax):
```python
gen = (x**2 for x in range(10))   # parentheses, not brackets
```

**Generators vs lists:**
| | List comprehension | Generator expression |
|---|---|---|
| Syntax | `[x**2 for x in ...]` | `(x**2 for x in ...)` |
| Compute | All at once | One at a time |
| Memory | High | Low |
| Reusable | Yes | No (exhausted after one pass) |

---

## Key Syntax Summary

```python
# Control Flow
if condition:
elif condition:
else:

# Loops
for item in iterable:
for i in range(start, stop, step):
while condition:
break    # exit loop
continue # skip to next iteration

# Functions
def name(arg, *args, kwarg=default, **kwargs):
    """docstring"""
    return value

lambda x: expression

# Classes
class Name(Parent):
    def __init__(self, ...):
        self.attr = ...
    def __repr__(self):
        return ...
    def __call__(self, ...):
        return ...

# Comprehensions
[expr for x in iterable]
[expr for x in iterable if condition]
{expr for x in iterable}
{k: v for x in iterable}
(expr for x in iterable)   # generator

# Iterators
iter(obj), next(obj)
enumerate(iterable)
zip(iter1, iter2)
map(func, iterable)
filter(func, iterable)

# itertools
from itertools import permutations, combinations, product, chain
```
