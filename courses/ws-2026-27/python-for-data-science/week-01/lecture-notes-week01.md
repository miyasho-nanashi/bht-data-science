# Python for Data Science — Week 1 Lecture Notes
**Course:** Python for Data Science
**Lecturer:** Felix Biessmann
**Schedule:** Lectures Wed 10:00–11:30 D118, Exercises Wed 08:30–10:00 D138L
**Institution:** BHT Berlin, Master Data Science, WiSe 2026/27

---

## Assessment
- **20%** — Multiple choice questions (Moodle, remote OK)
- **20%** — Coding exercises (in-person)
- **60%** — Final exam

## Recommended Books (with free GitHub repos)
- Jake Vanderplas: *Whirlwind Tour of Python* — https://github.com/jakevdp/WhirlwindTourOfPython
- Jake Vanderplas: *Python Data Science Handbook* — https://github.com/jakevdp/PythonDataScienceHandbook
- Wes McKinney: *Python for Data Analysis* — https://github.com/wesm/pydata-book
- Andreas Mueller: *Introduction to ML with Python* — https://github.com/amueller/introduction_to_ml_with_python
- Joel Grus: *Data Science from Scratch* — https://github.com/joelgrus/data-science-from-scratch
- Aurelien Geron: *Hands-on ML with Scikit-Learn, Keras and TensorFlow* — https://github.com/ageron/handson-ml2

---

## Week 1 Content

### Why Python?
- Most popular language for Data Science / Machine Learning
- Simple to learn, versatile, no boilerplate code, huge community and ecosystem
- `import this` in a Python shell → prints the **Zen of Python** (design philosophy)

**Key DS libraries:**
NumPy, SciPy, Matplotlib, IPython, Pandas, scikit-learn, TensorFlow, PyTorch

---

### Setting Up Python

**Install options (pick one):**
- Download from https://www.python.org/downloads/
- Homebrew on macOS: `brew install python`
- Anaconda / Miniforge (GUI-friendly)
- JupyterHub on BHT cluster (runs in browser, no install)
- Google Colab / Kaggle Notebooks (cloud)

**Install packages:**
```bash
pip install [packagename]          # standard
conda install [packagename]        # Anaconda
uv pip install [packagename]       # modern, fast alternative
```

**Modern tooling (not required for course, but used in industry):**
- `uv` — fast package/project manager (replaces pip/venv)
- `ruff` — linter + formatter (replaces flake8 + black)
- `JupyterLab` — modern notebook UI (`jupyter lab`)
- `pytest` — testing framework

---

### Virtual Environments

Different projects need different package versions → use a virtual environment to isolate them.

```bash
# Using built-in venv
python3 -m venv venv
source venv/bin/activate

# Using conda
conda create -n venv python=3.12
conda activate venv

# Using uv
uv venv
```

**Course setup (Room D138L):**
```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install jupyter
pip install -r requirements.txt    # installs matplotlib, numpy, jupyter
```

**requirements.txt (week 1):**
```
matplotlib==3.4.3
numpy==1.21.2
jupyter==1.0.0
```

---

### Ways to Run Python Code

| Option | Command | Pros | Cons |
|---|---|---|---|
| Python shell | `python` | interactive | very inconvenient |
| IPython shell | `ipython` | docs, debug, tab-complete, history | hidden state |
| Python script | `python file.py` | version control, reproducible | not interactive |
| Jupyter Notebook | `jupyter notebook` | inline plots, markdown, shareable | hidden state, harder version control |
| JupyterLab | `jupyter lab` | modern interface | same as notebook |

**Hidden state:** code cells can be run out of order → variables may have values you don't expect. Restart kernel to clear.

---

### IPython & Jupyter — Useful Commands

| Command | What it does |
|---|---|
| `object?` | Show documentation for any object or function |
| `%timeit code` | Benchmark how fast a line of code runs |
| `%debug` | Open debugger at the last error — inspect variables at the crash point |
| `%paste` | Paste clipboard content with correct indentation |
| `%run file.py` | Run a Python script from inside IPython/Jupyter |
| `!shell_command` | Run a shell command from inside a notebook cell |

**Example — inspect a variable:**
```text
In [9]: b = [1, 2, 3]
In [10]: b?
Type: list   Length: 3   ...
```

**Example — document your own function:**
```python
def add_numbers(a, b):
    """
    Add two numbers together

    Returns
    -------
    the_sum : type of arguments
    """
    return a + b
```
Then `add_numbers?` shows the docstring in IPython.

---

### Python Syntax Basics

**Comments:**
```python
# this is a comment
```
No multi-line comment syntax — use `#` on each line (editor handles it).

**End of line terminates a statement** — no `;` needed (unlike Java/C):
```python
x = 1 + 2   # fine
x = 1 + 2;  # also works but not Pythonic
```

Multiline statements:
```python
x = 1 + 2 + \
    3 + 4       # backslash continuation
y = [1, 2,
     3, 4]      # grouping (preferred)
```

**Indentation is mandatory:**
```python
for i in range(10):
    if i < 5:
        print("Lower")
    else:
        print("Higher")
```
After every `:` a new indented block begins. Do not mix tabs and spaces. Style guide: https://peps.python.org/pep-0008/

---

### Week 1 Exercise File

`some_file.py` — used to demonstrate running a script:
```python
print("hello world")
```

Run from terminal: `python some_file.py`
Run from Jupyter: `!python some_file.py` or `%run some_file.py`

---

---

## Setup Done on My Laptop (Week 1)

Conda blocked (HTTP 403 — Anaconda requires account for free tier). Used plain venv instead.

**One-time setup (already done):**
```bash
python3 -m venv ~/venvs/ds-python
source ~/venvs/ds-python/bin/activate
pip install matplotlib numpy jupyter
```

**Every time you want to use Jupyter:**
```bash
source ~/venvs/ds-python/bin/activate
jupyter lab
```
Opens at http://localhost:8888/lab in your browser.

**To stop Jupyter:** press `Control-C` in the terminal

**To deactivate the environment:** type `deactivate`

The `(ds-python)` at the start of the terminal prompt means the virtual environment is active — pip and python point to this environment, not the system Python.

---

## Files in This Folder
- `intro.ipynb` — main lecture notebook
- `intro.slides.html` — slides version
- `requirements.txt` — course dependencies (matplotlib, numpy, jupyter)
- `some_file.py` — demo script (`print("hello world")`)
- `python_popularity.png` — PYPL popularity chart used in slides
