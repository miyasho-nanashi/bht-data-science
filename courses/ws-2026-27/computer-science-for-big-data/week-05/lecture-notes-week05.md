# CS for Big Data — Week 5 Lecture Notes
**BHT Berlin | WS 2026/27 | Nov 2, 2026**

---

## Topics Covered
- Assignment B: Structured Python Project (py-fun)
- Project scaffold and build process
- Git workflow — branches and submodules
- Calculator implementation — multi-language, factorize, singleton

---

## Assignment B: py-fun — Step 1 Questions

### 1. What is a project scaffold?

A project scaffold is the initial directory and file structure that organises a software project before any real code is written. It defines *where* code, tests, documentation, and build files live.

For py-fun:
```
py-fun/
├── main.py            ← entry point (run directly)
├── makefile           ← build automation
├── requirements.txt   ← dependencies
├── setup.py           ← packaging config
├── src/               ← application source code
│   └── calculator/
├── tests/             ← test code (mirrors src/)
└── docs/              ← documentation
```

### 2. What is a software build process?

The build process is the automated sequence of steps that transforms raw source code into a finished, distributable artefact. It covers fetching dependencies, running tests, generating documentation, and packaging the output.

For py-fun: `make build` triggers the full sequence.

### 3. When does it start and end?

- **Starts:** when triggered — `make build`, a git push, or a scheduled nightly run
- **Ends:** with a clear outcome — *success* (artefact produced, all tests pass) or *failure* (any step breaks the chain)

### 4. What are build steps and outputs?

| Build step | Command | Output |
|---|---|---|
| Install dependencies | `make install` | packages in site-packages |
| Run tests | `make tests` | pass/fail report |
| Build docs | `cd docs; make html` | `docs/_build/html/` |
| Package | `make package` | `build/py-fun-SNAPSHOT-0.1.0.tar` |

### 5. What is make?

`make` is a Unix build tool that reads a `makefile` and executes *goals* (named tasks) and their *recipes* (shell commands). Each goal can depend on other goals, forming a build chain.

```makefile
install:
    pip install -r requirements.txt

run:
    python main.py
```

Running `make install` executes the pip command. You don't need to remember long commands — just `make install`, `make run`, `make build`.

### 6. What is requirements.txt and how is it used?

`requirements.txt` lists the Python packages the project depends on:
```
pytest
sphinx
```

Used with:
```bash
pip install -r requirements.txt   # installs everything at once
```

In py-fun: `make install` runs this. On a build server or fresh container, this single command reproduces the entire dependency environment.

### 7. What is a Build Server? What does it mean for Python?

A build server (e.g. GitHub Actions, Jenkins) automatically runs the full build on every code change. It:
- Clones the repo fresh
- Installs dependencies
- Runs tests
- Packages the artefact

**Python implication:** The build server starts with nothing pre-installed. `requirements.txt` must list every dependency — if anything is missing, the build fails even though it works locally.

### 8. What are Nightly Builds?

A nightly build is a scheduled automated build that runs once per day (usually overnight). It catches problems that accumulate over time — dependency drift, test rot, integration issues — even when no developer is actively pushing code.

### 9. Scripts vs Modules vs Packages vs Libraries

| Term | What it is | Example in py-fun |
|---|---|---|
| **Script** | `.py` file run directly (`python file.py`) | `main.py` |
| **Module** | `.py` file imported by other code | `src/calculator/calculator.py` |
| **Package** | Directory with `__init__.py` | `src/calculator/` |
| **Library** | Distributed collection of packages (installed via pip) | `pytest`, `sphinx` |

Key distinction: scripts *run*, modules *are imported*, packages *organise* modules, libraries *are distributed*.

### 10. What is `__init__.py` used for?

`__init__.py` makes a directory a Python **package** — without it, Python won't treat the folder as importable. Two roles:

1. **Mark the package:** even an empty `__init__.py` enables `import src.calculator`
2. **Control the public API:** by importing selected names, it decides what callers see:

```python
# src/calculator/__init__.py
from .calculator import Calculator   # export Calculator class
from .main import main               # export main function
```

So `main.py` can write cleanly:
```python
from src.calculator import Calculator
```

---

## py-fun — Build Setup (Step 2–4)

### Terminal commands to set up the project from scratch

```bash
# 1. Create scaffold
mkdir ~/workspaces/py-fun && cd ~/workspaces/py-fun
mkdir -p src/calculator tests/calculator docs

# 2. Initialize git
git init
git commit --allow-empty -m "root commit (empty)"

# 3. Add .gitignore
curl -sL https://raw.githubusercontent.com/sgra64/py-fun/main/.gitignore -o .gitignore
git add .gitignore && git commit -m "add .gitignore"

# 4. Git submodules on separate branch
git switch -c git-modules
git submodule add -f https://github.com/sgra64/gitmodule-vscode-py .vscode
git commit -m "add git-submodule: .vscode"
git submodule add -f https://github.com/sgra64/dev-container-python .devcontainer
git commit -m "add git-submodule: .devcontainer"
git switch main

# 5. Fetch and commit project files
curl -sL https://raw.githubusercontent.com/sgra64/py-fun/main/makefile -o makefile
curl -sL https://raw.githubusercontent.com/sgra64/py-fun/main/requirements.txt -o requirements.txt
git add makefile requirements.txt && git commit -m "add makefile, requirements.txt"

# 6. Build and run
make install
make run
```

---

## Calculator Implementation (Steps 5–7)

### Key design decisions

**Singleton pattern** — only one Calculator instance ever exists:
```python
def __new__(cls):
    if cls._instance is None:
        cls._instance = super().__new__(cls)
    return cls._instance
```
Both `c1 = Calculator()` and `c2 = Calculator()` return the same object.

**Multi-language number names** — a dictionary maps names to digits:
```python
_NAMES = {
    'one': 1, 'two': 2,           # English
    'ein': 1, 'zwei': 2,          # German
    'uno': 1, 'dos': 2,           # Spanish
    'один': 1, 'два': 2,          # Russian
    '一': 1, '二': 2,              # Chinese
}
```

**Latin numerals** — parsed by checking 2-char pairs first (IX, XL, CM) before single chars:
```python
_LATIN_PAIRS = {'CM': 900, 'XC': 90, 'XL': 40, 'IX': 9, 'IV': 4}
_LATIN_SINGLE = {'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1}
```

**Prime factorization** — trial division algorithm:
```python
def factorize(self, n):
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)   # n itself is prime
```

### Full output (make run)
```
same Calculator instance
 1: c1.add(1, 2)              -> 3
 2: c2.add(8, 3)              -> 11
 3: c1.add("1", "1")          -> 2       ← string converted to int, not concatenated
 4: c1.add("1", "1.600")      -> 2.6
 5: c1.add("three", "1.600")  -> 4.6
 6: c1.add("cinco", "siete")  -> 12
 7: c1.add("семь", "восемь")  -> 15
 8: c1.add("III", "   VIII")  -> 11
 9: c1.add("三", "五")         -> 8
10: c1.add("0", "X")          -> 10
...
23: c2.factorize(100000039)   -> [100000039]   ← prime number
```

---

## Git Commit Log (Step 8)

```
* add main.py, src/main.py, src/__init__.py, results.txt
* add docs
* add setup.py
* add src
* add makefile, requirements.txt
| * add git-submodule: .devcontainer   ← git-modules branch
| * add git-submodule: .vscode
|/
* add .gitignore
* root commit (empty)
```

Two branches:
- `main` — all assignment code
- `git-modules` — demonstrates git submodule concept (.vscode, .devcontainer)
