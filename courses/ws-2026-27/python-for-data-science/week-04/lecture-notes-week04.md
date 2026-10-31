# Python for Data Science — Week 4 Lecture Notes
**Course:** Python for Data Science  
**Lecturer:** Felix Biessmann  
**Date:** Wednesday, October 29, 2026  
**Topic:** Errors, Modules & File IO

---

## 1. Errors

There are **three types** of errors in Python. Knowing which type you have determines how to fix it.

### 1.1 Syntax Errors

Code that violates Python grammar — detected *before* the program runs. The interpreter refuses to execute at all.

```python
# Missing colon after if
if x > 0
    print("positive")   # SyntaxError: expected ':'
```

- Caught: by the parser at load time
- Fix: read the error message, find the offending line

---

### 1.2 Runtime Errors (Exceptions)

Code that is syntactically valid but fails *during* execution. These are catchable with `try/except`.

Common runtime errors:

| Error | Cause | Example |
|---|---|---|
| `NameError` | Variable not defined | `print(x)` when `x` was never assigned |
| `TypeError` | Wrong type passed | `"hello" + 5` |
| `IndexError` | List index out of bounds | `lst[10]` when list has 3 items |
| `ZeroDivisionError` | Division by zero | `1 / 0` |
| `ValueError` | Right type, wrong value | `int("abc")` |

```python
x = 10 / 0    # ZeroDivisionError: division by zero
```

---

### 1.3 Semantic Errors (Logic Errors)

Code that runs without crashing but produces the **wrong result**. These are the hardest bugs to find.

```python
def average(lst):
    return sum(lst) / len(lst) + 1   # Bug: +1 should not be here
                                      # No error, just wrong answer
```

- No error message — you have to reason about what the output *should* be
- Fix: add print statements, use a debugger, write tests

---

### 1.4 Catching Runtime Errors with `try / except`

```python
try:
    result = 10 / 0
except:
    print("Something went wrong")
```

**Catching a specific error type** (preferred — more explicit):

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Can't divide by zero")
```

**Accessing the error message** with `as err`:

```python
try:
    x = undefined_variable
except NameError as err:
    print(f"Caught: {err}")   # Caught: name 'undefined_variable' is not defined
```

**Multiple except blocks** — catch different errors separately:

```python
def safe_access(lst, index):
    try:
        return lst[index]
    except IndexError:
        return "Index out of range"
    except TypeError:
        return "Index must be an integer"
```

Fraud example — safe division for computing fraud rates:

```python
def fraud_rate(fraud_count, total):
    try:
        return fraud_count / total
    except ZeroDivisionError:
        return 0.0    # no transactions → rate is 0, not an error
```

---

### 1.5 Raising Errors Explicitly with `raise`

You can raise errors yourself when input is invalid:

```python
def sqrt(x):
    if x < 0:
        raise ValueError(f"sqrt requires non-negative number, got {x}")
    return x ** 0.5

sqrt(-1)   # ValueError: sqrt requires non-negative number, got -1
```

Use `raise` to enforce contracts: if a caller passes bad input, make it fail loudly rather than silently returning a wrong value.

---

### 1.6 Logging Warnings Instead of Raising

When something is suspicious but not fatal, use `warnings.warn()` instead of raising:

```python
import warnings

def process_score(score):
    if score > 1.0:
        warnings.warn(f"Score {score} > 1.0 — expected [0, 1]", UserWarning)
    return score
```

- `raise` → stops execution immediately (hard error)
- `warnings.warn()` → logs a warning and continues (soft error)

Use warnings when you want to alert developers without crashing the program.

---

## 2. Modules

A **module** is a Python file you can import into another file. Python's standard library and third-party packages (like NumPy, pandas) are all modules.

### 2.1 Four Import Styles

| Style | Syntax | Notes |
|---|---|---|
| **Explicit** (best) | `import math` | Access as `math.cos(x)` — clear where it came from |
| **Alias** (ok) | `import numpy as np` | Common convention — `np.array()` |
| **Named import** (ok) | `from math import cos, pi` | Import specific names — `cos(x)` without prefix |
| **Wildcard** (bad!) | `from math import *` | Imports everything — pollutes namespace |

```python
# Best practice
import math
math.sqrt(16)   # 4.0
math.pi         # 3.14159...

# Alias — universally accepted convention
import numpy as np
np.array([1, 2, 3])

# Named — fine for specific things
from math import cos, pi
cos(pi)         # -1.0

# AVOID — you can't tell where cos came from later
from math import *
cos(0)          # 1.0  ← which cos? math.cos or something else?
```

**Why is `import *` bad?** — **Name shadowing**. If you define a function called `cos()` in your code and then do `from math import *`, the `import *` overwrites your function silently.

```python
def cos(x):
    return "my custom cos"

from math import *   # now cos is math.cos — your function is gone!
cos(0)               # 1.0, not "my custom cos"
```

---

### 2.2 Creating Your Own Module

Any `.py` file is a module. Create `mymodule.py`:

```python
# mymodule.py
def greet(name):
    return f"Hello, {name}!"

PI = 3.14159
```

Then import it in another file in the same directory:

```python
import mymodule
mymodule.greet("Alice")   # "Hello, Alice!"
mymodule.PI               # 3.14159
```

---

## 3. File IO

### 3.1 Opening Files

```python
f = open("data.txt")       # opens for reading (default mode)
content = f.read()
f.close()                  # must close manually!
```

File **modes**:

| Mode | Meaning |
|---|---|
| `'r'` | Read text (default) |
| `'w'` | Write text (creates or overwrites) |
| `'rb'` | Read binary (bytes) |
| `'rt'` | Read text (explicit — same as `'r'`) |

> **Default mode is `'r'`** (text reading), not binary.

---

### 3.2 Context Manager — `with open() as f:`

The preferred way to open files. Automatically calls `f.close()` when the block exits — even if an exception occurs:

```python
with open("data.txt") as f:
    content = f.read()
    print(content)
# file is closed here automatically
```

Without the context manager, you must remember to call `f.close()` — and if an exception occurs between `open()` and `close()`, the file stays open (resource leak).

**Writing a file:**

```python
lines = ["first line", "second line", "third line"]

with open("output.txt", "w") as f:
    for line in lines:
        f.write(line + "\n")
```

---

### 3.3 Reading vs Writing

```python
# Read all content as one string
with open("input.txt") as f:
    text = f.read()

# Read line by line (memory-efficient for large files)
with open("input.txt") as f:
    for line in f:
        print(line.strip())

# Write text
with open("output.txt", "w") as f:
    f.write("Hello, file!")
```

---

### 3.4 Binary Files and Encoding

Text files contain human-readable characters. Binary files contain raw bytes.

```python
# Read as bytes
with open("image.png", "rb") as f:
    data = f.read()   # data is type bytes, not str
```

**Converting bytes to text:**

```python
data = b"\x48\x65\x6c\x6c\x6f"   # bytes literal
text = data.decode("utf8")         # "Hello"
```

> **Why decoding can fail:** UTF-8 uses variable-length encoding (1–4 bytes per character). If you read a chunk that cuts a multi-byte character in the middle, `.decode('utf8')` raises a `UnicodeDecodeError`.

```python
# This might fail if emoji or non-ASCII chars span a chunk boundary
chunk = f.read(100)
text = chunk.decode("utf8")   # UnicodeDecodeError if chunk cuts a character
```

---

## 4. Week 4 Coding Exercises

The in-class exercises in the Jupyter notebook practiced error handling with functions.

### Exercise: safe_divide

Write a function that divides two numbers and handles the division-by-zero case:

```python
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None   # or 0.0, or raise, depending on requirements

safe_divide(10, 2)    # 5.0
safe_divide(10, 0)    # None
```

### Exercise: validate_risk_score

Raise a `ValueError` if a score is outside the valid range [0, 1]:

```python
def validate_risk_score(score):
    if not isinstance(score, (int, float)):
        raise TypeError(f"Expected number, got {type(score).__name__}")
    if score < 0 or score > 1:
        raise ValueError(f"Score must be in [0,1], got {score}")
    return score

validate_risk_score(0.7)    # 0.7
validate_risk_score(1.5)    # ValueError: Score must be in [0,1], got 1.5
validate_risk_score("high") # TypeError: Expected number, got str
```

### Exercise: read_and_count

Read a text file and count how many lines it has:

```python
def count_lines(filepath):
    try:
        with open(filepath) as f:
            return sum(1 for _ in f)
    except FileNotFoundError as err:
        print(f"File not found: {err}")
        return 0
```

---

## 5. Quiz 4 — Errors and File IO

### Q1: Name the three types of errors in Python

| Type | When | Catchable? |
|---|---|---|
| **Syntax** | Before execution (parse time) | No |
| **Runtime** (Exception) | During execution | Yes — with `try/except` |
| **Semantic** (Logic) | During execution, wrong result | No error raised |

### Q2: What does `try/except` catch?

`try/except` catches **runtime errors** only. Syntax errors are caught before the program starts. Semantic errors produce no error — the program just returns a wrong answer.

### Q3: Which import style is best practice?

```python
import math           # BEST — explicit, avoids name collisions
import numpy as np    # OK — accepted alias convention
from math import cos  # OK — explicit named import
from math import *    # BAD — name shadowing risk
```

**`from module import *` is problematic** because it dumps all names from the module into your namespace, which can silently overwrite your own functions.

### Q4: File IO — what is the default mode?

- `open("file.txt")` — default mode is **`'r'`** (text reading), **not binary**
- To read bytes, you must explicitly use `'rb'`
- Bytes objects need `.decode('utf8')` to become strings
- The `with open() as f:` pattern automatically closes the file in all cases (success or exception)

**Correct True/False statements for Q4:**
- "Bytes need to be decoded to be read as text" — **True** ✓
- "The `with open()` context manager closes the file automatically" — **True** ✓
- "The default file open mode is binary reading" — **False** ✗ (default is text `'r'`)

---

## Key Syntax Summary

```python
# Error handling
try:
    risky_operation()
except SpecificError as err:
    print(err)

raise ValueError("message")         # raise explicitly
warnings.warn("message", UserWarning)  # soft warning

# Imports (best to worst)
import module                        # best
import module as alias               # ok
from module import name1, name2      # ok
from module import *                 # avoid

# File IO
with open("file.txt") as f:          # read text (default 'r')
    content = f.read()

with open("file.txt", "w") as f:     # write text
    f.write("hello\n")

with open("file.bin", "rb") as f:    # read bytes
    data = f.read()
    text = data.decode("utf8")       # bytes → str
```
