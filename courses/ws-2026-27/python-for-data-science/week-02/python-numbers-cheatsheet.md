# Python Numbers — Cheat Sheet
**Course:** Python for Data Science | Week 2 prep
**Source:** https://www.simplilearn.com/tutorials/python-tutorial/python-numbers

---

## Three Number Types

| Type | Description | Example |
|---|---|---|
| `int` | Whole numbers, no decimal | `42`, `-19`, `0` |
| `float` | Numbers with decimal point | `3.14`, `-0.001`, `2.0` |
| `complex` | Real + imaginary part (`j`) | `2 + 3j`, `-1j` |

```python
x = 42        # int
y = 3.14      # float
z = 2 + 3j    # complex

type(x)   # <class 'int'>
type(y)   # <class 'float'>
type(z)   # <class 'complex'>
```

---

## Arithmetic Operators

| Operator | Name | Example | Result |
|---|---|---|---|
| `+` | Addition | `3 + 2` | `5` |
| `-` | Subtraction | `3 - 2` | `1` |
| `*` | Multiplication | `3 * 2` | `6` |
| `/` | True division | `5 / 2` | `2.5` (always float) |
| `//` | Floor division | `5 // 2` | `2` (rounds down) |
| `%` | Modulo (remainder) | `5 % 2` | `1` |
| `**` | Exponent | `2 ** 3` | `8` |

---

## Type Conversion

**Implicit** — Python does it automatically:
```python
5 / 2       # → 2.5  (int / int = float)
3 + 1.0     # → 4.0  (int + float = float)
```

**Explicit** — you do it manually:
```python
int(3.9)    # → 3    (truncates, does NOT round)
int("42")   # → 42
float(5)    # → 5.0
float("3.14") # → 3.14
str(42)     # → "42"
```

---

## Swapping Variables

```python
a, b = 5, 10
a, b = b, a   # no temp variable needed
# a = 10, b = 5
```

---

## Useful Built-in Functions

| Function | What it does | Example |
|---|---|---|
| `abs(x)` | Absolute value | `abs(-5)` → `5` |
| `round(x, n)` | Round to n decimals | `round(3.145, 2)` → `3.15` |
| `max(a, b)` | Largest value | `max(3, 7)` → `7` |
| `min(a, b)` | Smallest value | `min(3, 7)` → `3` |
| `pow(x, y)` | x to the power y | `pow(2, 3)` → `8` |

---

## f-strings (formatted output)

```python
x = 3.14159
print(f"Value is {x}")          # Value is 3.14159
print(f"Rounded: {x:.2f}")      # Rounded: 3.14
print(f"Int part: {int(x)}")    # Int part: 3
```

---

## Decimal Module (high precision)

Use when floating-point rounding matters (e.g. money):
```python
from decimal import Decimal, getcontext

getcontext().prec = 4           # set precision to 4 digits

a = Decimal("0.1")
b = Decimal("0.2")
print(a + b)                    # 0.3  (not 0.30000000000000004)
```

Regular float problem:
```python
0.1 + 0.2   # → 0.30000000000000004  (floating-point drift)
```

---

## math Module (common functions)

```python
import math

math.sqrt(16)    # → 4.0
math.floor(3.9)  # → 3
math.ceil(3.1)   # → 4
math.pi          # → 3.141592653589793
math.e           # → 2.718281828459045
```
