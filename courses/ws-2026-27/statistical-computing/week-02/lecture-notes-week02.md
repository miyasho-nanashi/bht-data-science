# Statistical Computing — Week 2: R Basics & Frequency Data

**Course:** Statistical Computing | **Lecturer:** Prof. Dr. Ulrike Grömping  
**Date:** 2026-10-14 (Week 2 — first exercise session)  
**Exercises covered:** Exercise 01 (R 101) + Exercise 02 (Frequency Data)

---

## Part 1: R Fundamentals (Exercise 01)

### Expressions vs Assignments

- **Expression** — displays result, not stored in memory: `2 + 2`
- **Assignment** — stores result with `<-`, nothing printed: `a <- 2 + 2`
- Send script lines to console: **Ctrl+Enter**

### Arithmetic Operators

| Operator | Meaning | Example | Result |
|----------|---------|---------|--------|
| `+` `-` `*` `/` | Standard | `87 - 105` | `-18` |
| `^` | Power | `6^3` | `216` |

### Operator Precedence (high → low)

| Priority | Operator |
|----------|----------|
| 1 (highest) | `(...)` — parentheses |
| 2 | `^` — power |
| 3 | `:` — sequence |
| 4 | `*`, `/` |
| 5 (lowest) | `+`, `-` |

**Key gotcha:** `1:5^2` evaluates as `1:25` (not `1,4,9,16,25`) — the `:` operator runs *after* `^`.

### Mathematical Functions

| Function | What it does | Example | Result |
|----------|-------------|---------|--------|
| `sqrt(x)` | √x | `sqrt(729)` | `27` |
| `exp(x)` | eˣ | `exp(5)` | `148.41` |
| `log(x)` | ln(x) — natural log | `log(2)` | `0.693` |
| `log(x, base=2)` | log₂(x) | `log(64, base=2)` | `6` |
| `log10(x)` | log₁₀(x) | `log10(1000)` | `3` |
| `abs(x)` | \|x\| | `abs(-5)` | `5` |

> `ln(e⁵) = 5` — log and exp cancel out. `log(exp(5))` → `5`.

### Creating Vectors

```r
c(0, 4, 9, 100)          # combine: 0 4 9 100
1:10                      # sequence: 1 2 3 4 5 6 7 8 9 10
seq(0, 10, 2)             # from 0 to 10, step 2: 0 2 4 6 8 10
seq(3, 10, 2)             # odd numbers 3–9: 3 5 7 9
rep(0, times=3)           # 0 0 0
rep(c(1,2,3), each=3)     # 1 1 1 2 2 2 3 3 3
rep(c(1,2,3), times=3)    # 1 2 3 1 2 3 1 2 3

x <- c(0, 4, 9, 100, -1)
y <- c(x, 10, 11, x)     # y has length 12
length(y)                 # 12
```

### Vector Types

| Type | Creation example | Notes |
|------|-----------------|-------|
| numeric | `c(1, 2.5, -3)` | default |
| character | `c("yes", "no", "maybe")` | strings in quotes |
| logical | `c(TRUE, FALSE, TRUE)` | only T/F |
| factor | `factor(c("low","high","medium"))` | categorical with levels |

**Factor level order matters** — default is alphabetical. Set it explicitly:

```r
# Alphabetical (default): high < low < medium — doesn't make sense!
myFactor <- factor(c("low", "high", "medium", "medium", "high"))

# Correct ordering:
myFactor <- factor(c("low", "high", "medium", "medium", "high"),
                   levels = c("low", "medium", "high"))
```

### Vector Arithmetic (element-wise)

```r
x <- c(0, 4, 9, 100, -1)
2 * x        # 0  8  18  200  -2
x^2          # 0  16  81  10000  1
sqrt(x)      # 0  2  3  10  NaN  (NaN for negative)
log(x)       # -Inf  1.386  2.197  4.605  NaN
```

**Recycling:** if vectors differ in length, the shorter one repeats from the start:
```r
c(1,2,3,4,5,6) + c(10,20)   # → 11 22 13 24 15 26
```

### Subsetting Vectors

```r
x <- c(10, 20, 30, 40, 50)

# Positional subsetting (R uses 1-indexing, not 0!)
x[1]           # 10 — first element
x[1:3]         # 10 20 30
x[c(1,3,5)]    # 10 30 50

# Logical subsetting
x >= 30                         # FALSE FALSE TRUE TRUE TRUE
x[x >= 30]                      # 30 40 50
x[c(TRUE,FALSE,TRUE,FALSE,TRUE)] # 10 30 50

# Combining conditions
x[x < 20 | x > 40]   # OR:  10 50
x[x > 10 & x < 40]   # AND: 20 30
```

---

## Part 2: Frequency Data (Exercise 02)

### Loading and Inspecting a Data Frame

```r
Gotham <- read.csv(file = "data/GU.csv")  # read CSV file

nrow(Gotham)      # number of rows (observations)
ncol(Gotham)      # number of columns (variables)
dim(Gotham)       # both at once: rows, columns
class(Gotham)     # "data.frame"
names(Gotham)     # variable names (column headers)
str(Gotham)       # compact overview: type + first few values per column

Gotham$Income          # access the Income column
class(Gotham$Income)   # type of that variable
```

### Four Types of Frequency

| Type | Symbol | R code |
|------|--------|--------|
| Absolute frequency | nᵢ | `table(x)` |
| Relative frequency | hᵢ | `prop.table(table(x))` |
| Cumulative absolute | Nᵢ | `cumsum(table(x))` |
| Cumulative relative | Hᵢ | `cumsum(prop.table(table(x)))` |

**All four in one table:**
```r
tab <- table(Gotham$DegreeSubject)

cbind(
  n_i  = tab,
  h_i  = round(prop.table(tab), 3) * 100,
  N_i  = cumsum(tab),
  H_i  = round(cumsum(prop.table(tab)), 3) * 100
)
```

**`cbind`** stacks columns side by side. **`rbind`** stacks rows on top of each other.

> **When do cumulative frequencies make sense?**  
> Only for **ordinal or discrete** variables — where the order of categories is meaningful.  
> For a nominal variable like `DegreeSubject` (no natural order), cumulative sums are arbitrary and uninterpretable.

### Graphics for Frequency Data

```r
# Bar chart — for categorical or discrete variables
barplot(table(Gotham$DegreeSubject),
        main = "26 Gotham City Uni Students",
        sub  = "Degree Subject",
        ylab = "Frequency",
        col  = c("lightgreen", "lightpink", "lightblue", "orange"))

# Bar chart with continuous variable = bad idea (too many unique bars)

# Histogram — for continuous variables (bins the data into ranges)
hist(Gotham$Income,
     main = "Income Distribution",
     xlab = "Annual Income",
     col  = "lightblue")
```

**Bar chart vs histogram:**
- Bar chart: one bar per *category* — bars are separated (categories are discrete)
- Histogram: bars represent *ranges* — bars touch (values are continuous)

### Bivariate Frequency Tables

```r
require(vcd)
data("Punishment")     # load the Punishment dataset
?Punishment            # documentation

# Cross-table of absolute frequencies
pun_tab <- xtabs(Freq ~ attitude + education, data = Punishment)
pun_tab

# Relative frequencies
prop.table(pun_tab)              # overall proportions (total = 1)
prop.table(pun_tab, margin = 1)  # row percentages (each row sums to 1)
prop.table(pun_tab, margin = 2)  # column percentages (each column sums to 1)
```

**Which margin?** Think cause → consequence:
- Education likely shapes attitude, not the reverse
- Condition on education (the cause) → use **column percentages** (`margin = 2`)
- This answers: "among people with elementary education, what % oppose punishment?"

**Graphical displays for bivariate data:**
```r
barplot(pun_tab, beside = TRUE)          # grouped bar chart
mosaicplot(pun_tab)                      # mosaic plot (area = frequency)
```

---

## Part 3: Statistical Concepts

### Population, Sample, n

| Term | German | Meaning |
|------|--------|---------|
| Population | Grundgesamtheit | All units of interest (complete set) |
| Sample | Stichprobe | The subset actually observed/measured |
| Sample size | Stichprobenumfang | Count of observations: n |

**Example:** 1251 students enrolled. 500 are surveyed.
→ Population = 1251 students. Sample = the 500 surveyed. n = 500.

### Variable Types

| Type | Description | Can be ordered? | Example |
|------|-------------|-----------------|---------|
| **Nominal** | Named categories, no order | No | Manufacturer, colour, DegreeSubject |
| **Binary** | Exactly 2 categories | Special case | Built-in speakers (yes/no) |
| **Ordinal** | Ordered categories, gaps unequal | Yes | Satisfaction 1–5 stars |
| **Discrete** | Countable integers | Yes | Number of USB ports, siblings |
| **Continuous** | Any real value in a range | Yes | Diagonal (inches), response time (ms) |

> **Why it matters:** variable type determines which statistical methods are valid.  
> Cumulative frequencies → ordinal/discrete only. Mean → continuous/discrete only.

---

## Written Exercise Answers

### Exercise 4.1 — Fill in the gaps

> "The **population** consists of all 1251 students, whereas the students who took part in the survey is a **sample**. The **sample size** is n = 500."

### Exercise 4.2 — Frequency table by hand

Raw data (25 garage customers): s,a,s,s,u,s,s,a,a,s,s,a,u,a,a,s,u,a,a,u,a,a,s,s,a

Count: **s = 9, a = 11, u = 5** (total = 25 ✓)

Ordered by satisfaction level (u → a → s makes the cumulative meaningful):

| Category | nᵢ | hᵢ | Nᵢ | Hᵢ |
|----------|----|----|----|----|
| u (unsatisfied) | 5 | 0.20 | 5 | 0.20 |
| a (average) | 11 | 0.44 | 16 | 0.64 |
| s (satisfied) | 9 | 0.36 | 25 | 1.00 |
| **Total** | **25** | **1.00** | | |

**Reading Hᵢ:** H(a) = 0.64 → 64% of customers rated the service as average or worse.

### Exercise 4.3 — Bivariate row percentages

Raw table (1456 Danish survey respondents, 1979):

```
             attitude
education     no    moderate    Row total
elementary   205      741         946
secondary    133      230         363
high          72       75         147
```

Row percentages (divide each cell by its row total):

| Education | no (%) | moderate (%) |
|-----------|--------|--------------|
| elementary | 205/946 = **21.7%** | 741/946 = **78.3%** |
| secondary | 133/363 = **36.6%** | 230/363 = **63.4%** |
| high | 72/147 = **49.0%** | 75/147 = **51.0%** |

**Interpretation:** Higher education is associated with less support for corporal punishment. Among people with elementary education, 78% hold a moderate (supportive) attitude; this falls to just 51% for those with university education.

### Exercise 4.4 — Variable types (PC monitors)

| Variable | Type |
|----------|------|
| Manufacturer | Nominal |
| Type of screen | Nominal |
| Diagonal dimension (inches) | Continuous |
| Response time (ms) | Continuous |
| Connections (HDMI etc.) | Nominal |
| Number of USB ports | Discrete |
| Refresh rate (Hz) | Continuous |
| Built-in speakers (yes/no) | Binary |
| Features | Nominal |
| Colour | Nominal |
| Overall satisfaction (1–5 stars) | Ordinal |

---

## Part 4: Lecture Reading — Describing Categorical Data (Grömping, 2026-10-14)

*Reading material accompanying week 2: introduces the `catdata` package and expands on categorical visualisation techniques.*

---

### 4.1 The `reader` Dataset

```r
library(catdata)
data(reader)
str(reader)
```

The `reader` dataset: 1101 observations of newspaper readers with 4 categorical variables (Age, Education, Sex, Subscribed) plus a `Freq` column giving the count for each combination. This is a **frequency-format** dataset — each row represents a unique combination of categories with its count, not one row per person.

**Creating factor-coded version (`reader_f`):**

```r
reader_f <- reader
reader_f$Age       <- factor(ifelse(reader$Age == 1, "14-29",
                              ifelse(reader$Age == 2, "30-49", "50+")))
reader_f$Education <- factor(paste0("L", 1:4)[reader$Education - 10])
reader_f$Sex       <- factor(ifelse(reader$Sex == 1, "male", "female"))
reader_f$Subscribed <- factor(ifelse(reader$Subscribed == 1, "yes", "no"))
```

**Expanding to individual-row format (`reader_ind`):**

```r
# Each row in reader_f is repeated Freq times → one row per person
reader_ind <- as.data.frame(
  lapply(reader_f[, -5], function(obj) rep(obj, times = reader_f$Freq))
)
```

`lapply` applies `rep(obj, times=Freq)` to each column (excluding the Freq column), giving one row per individual. Useful when functions require individual-level data rather than frequency-table format.

---

### 4.2 Formal Notation for Categorical Frequency Tables

**Univariate (one categorical variable):**

| Symbol | Meaning | R code |
|--------|---------|--------|
| aⱼ | Category label (j = 1, …, k) | — |
| nⱼ | Absolute frequency (count) | `table(x)` |
| hⱼ = nⱼ/n | Relative frequency | `prop.table(table(x))` |
| Nⱼ = Σᵢ₌₁ʲ nᵢ | Cumulative absolute frequency | `cumsum(table(x))` |
| Hⱼ = Σᵢ₌₁ʲ hᵢ | Cumulative relative frequency | `cumsum(prop.table(table(x)))` |

**Bivariate (two categorical variables):**

| Symbol | Meaning |
|--------|---------|
| n_{jl} | Count in row j, column l (joint frequency) |
| n_{j•} = Σₗ n_{jl} | Row marginal total (sum across all columns) |
| n_{•l} = Σⱼ n_{jl} | Column marginal total (sum across all rows) |
| n_{••} = n | Grand total (all observations) |

Conditional relative frequencies: n_{jl} / n_{j•} (row %) or n_{jl} / n_{•l} (column %).

---

### 4.3 `xtabs()` — Formula-Based Tabulation

`xtabs()` uses R's formula syntax (`~`) and is preferred when working with a Freq column or when you want cleaner labelling than `table()`.

```r
# Univariate table from frequency-column data
xtabs(Freq ~ Age, data = reader_f)

# Bivariate contingency table from frequency-column data
tab2 <- xtabs(Freq ~ Age + Education, data = reader_f)
tab2

# If data has one row per individual (no Freq column), omit LHS:
xtabs(~ Age, data = reader_ind)
```

**Relative frequencies and margin checks:**

```r
# Row percentages (condition on Age)
reltab <- prop.table(tab2, margin = 1)
round(reltab, 3)

# Check: rows should sum to 1
addmargins(reltab, margin = 2)
```

> **Key difference from `table()`:** `xtabs()` uses formula syntax (variables on the right of `~`) and natively handles the Freq column (on the left). Both return contingency tables of the same class.

---

### 4.4 Default Plot Behaviour for Categorical Objects

R's `plot()` function detects the object type and chooses a plot automatically:

| Object type | `plot()` produces | Notes |
|-------------|-------------------|-------|
| `factor` | Barplot | Bars with gaps, frequencies |
| `table` (univariate) | Vertical lines | NOT a barplot — use `barplot()` for bars |
| `table` (bivariate) | Mosaic plot | Area of each tile ∝ frequency in that cell |

```r
# Factor → barplot
plot(reader_f$Age)

# table → vertical lines (not bars!)
tab1 <- xtabs(Freq ~ Age, data = reader_f)
plot(tab1)     # vertical line plot
barplot(tab1)  # actual barplot

# Bivariate table → mosaic plot
plot(tab2)     # tile areas reflect cell frequencies
```

**Mosaic plot** is useful for spotting which combinations are over- or under-represented relative to independence.

---

### 4.5 Alternative Chart Types for Categorical Data

**Horizontal bar chart** (useful when category labels are long):

```r
barplot(tab1, horiz = TRUE, las = 1,
        main = "Age distribution of readers",
        xlab = "frequency")
# horiz=TRUE → bars go left-right
# las=1 → axis labels always horizontal
```

**Stacked bivariate bar chart:**

```r
barplot(t(tab2),      # t() transposes: swaps rows/columns
        legend.text = TRUE,
        main = "Education by Age group",
        args.legend = list(ncol = 1, x = "right",
                           inset = -0.1, xpd = NA, bty = "n"))
```

`t()` transposes the table so that the outer grouping (x-axis) and bar segments switch. Use this to control what is grouped vs stacked.

**Relative frequency grouped bar chart:**

```r
reltab <- prop.table(tab2, margin = 1)   # row %

barplot(t(reltab),
        beside = TRUE,
        legend = TRUE,
        main  = "Education within each Age group",
        ylab  = "relative frequency",
        args.legend = list(title = "Education"))
```

**Pie chart — use with caution:**

```r
pie(tab1)   # only appropriate for nominal data with no natural order
```

> **Rule:** Never use a pie chart for ordinal categories (e.g. age groups with an order). Pie charts make it nearly impossible to judge relative sizes for more than 2–3 slices, and order is lost in the circular layout. Prefer a barplot.

---

### 4.6 Bar Chart Axis Rules

> **Rule 1:** The y-axis of a bar chart must start at **zero**. Truncating the axis (e.g. starting at 50%) exaggerates differences and misleads the reader.

> **Rule 2:** Never interrupt the y-axis on a **stacked** bar chart. For a simple bar chart, an interrupted axis is only acceptable if it is very clearly indicated and genuinely necessary.

These are chart integrity rules — violating them is not just aesthetic, it constitutes data misrepresentation.
