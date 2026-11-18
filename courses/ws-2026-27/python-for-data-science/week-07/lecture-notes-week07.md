# Python for Data Science — Week 7 Lecture Notes
**Course:** Python for Data Science  
**Lecturer:** Felix Biessmann  
**Date:** Wednesday, November 18, 2026  
**Topic:** Visualization — matplotlib, pandas plotting, seaborn, folium

---

## 1. Why Visualization?

Anscombe's Quartet: four datasets with **identical** summary statistics (mean, variance, correlation) that look completely different when plotted. Numbers alone lie — always plot your data.

The **Datasaurus Dozen** extends this: 12 datasets (including a dinosaur shape) with the same mean, std, and correlation. The lesson: summary statistics are necessary but never sufficient.

> Fraud/risk application: two seller cohorts can have the same average fraud rate but completely different distributions. One might be bimodal (mostly clean + a fraud cluster), the other uniform. The histogram reveals what the mean hides.

---

## 2. Matplotlib Basics

### 2.1 Setup

```python
%matplotlib inline
%config InlineBackend.figure_format = 'svg'
import matplotlib.pyplot as plt
import numpy as np

plt.style.use('ggplot')
```

Three ways to use matplotlib:
- **Jupyter notebook** — `%matplotlib inline`, figures embed in cell output
- **IPython shell** — `%matplotlib` enables interactive mode
- **Script** — call `plt.show()` at end to display

### 2.2 Two APIs

**MATLAB-style** (stateful — operates on "current" figure/axes):

```python
plt.figure()
plt.subplot(2, 1, 1)   # (rows, cols, panel_number)
plt.plot(x, np.sin(x))
plt.subplot(2, 1, 2)
plt.plot(x, np.cos(x))
```

**Object-oriented** (explicit — preferred for complex layouts):

```python
fig, ax = plt.subplots(2)   # returns figure + array of Axes
ax[0].plot(x, np.sin(x))
ax[1].plot(x, np.cos(x))
```

> **Rule:** use the OO API when you have multiple subplots or need to modify specific axes later.

### 2.3 Saving Figures

```python
fig.savefig('my_figure.png')   # auto-detects format from extension
fig.savefig('my_figure.pdf')
fig.savefig('my_figure.svg')
```

No need to call `plt.show()` before saving.

---

## 3. Line Plots

```python
x = np.linspace(0, 10, 1000)
plt.plot(x, np.sin(x))
```

### 3.1 Shorthand format string: `'[color][linestyle][marker]'`

```python
plt.plot(x, np.sin(x), 'k-o')   # black, solid, circle markers
plt.plot(x, x, '-g')             # solid green
plt.plot(x, x, '--c')            # dashed cyan
plt.plot(x, x, '-.k')            # dashdot black
plt.plot(x, x, ':r')             # dotted red
```

### 3.2 Line styles (long form)

```python
plt.plot(x, x, linestyle='solid')
plt.plot(x, x, linestyle='dashed')
plt.plot(x, x, linestyle='dashdot')
plt.plot(x, x, linestyle='dotted')
```

### 3.3 Colors

```python
plt.plot(x, np.sin(x), color='blue')        # name
plt.plot(x, np.sin(x), color='g')           # short code (r g b c m y k w)
plt.plot(x, np.sin(x), color='0.75')        # grayscale 0–1
plt.plot(x, np.sin(x), color='#FFDD44')     # hex
plt.plot(x, np.sin(x), color=(1.0,0.2,0.3)) # RGB tuple
plt.plot(x, np.sin(x), color='chartreuse')  # any HTML color name
```

### 3.4 Annotations

```python
plt.plot(x, np.sin(x))
plt.title("A Sine Curve")
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.legend(["sin"])
```

### 3.5 Axis limits

```python
plt.xlim(0, 5)
plt.ylim(-2, 2)
plt.ylim(2, -2)   # inverted y-axis — high values at bottom
```

---

## 4. Scatter Plots

```python
x = np.linspace(0, 10, 30)
y = np.sin(x)
plt.plot(x, y, 'o')   # simplest scatter: use 'o' marker with no line
```

Customising markers:

```python
plt.plot(x, y, '-p', color='gray',
         markersize=15, linewidth=4,
         markerfacecolor='white',
         markeredgecolor='gray',
         markeredgewidth=2)
```

| Marker code | Shape |
|---|---|
| `'o'` | circle |
| `'+'` | plus |
| `'d'` | diamond |
| `'x'` | cross |
| `'s'` | square |
| `'^'` | triangle |

---

## 5. Error Bars

Visualise measurement uncertainty. Essential for showing model confidence.

```python
N = 50
x = np.linspace(0, 10, N)
y_true = np.sin(x)
y_measured = y_true + 0.5 * np.random.randn(N)

plt.plot(x, y_true, 'r:', label='true')
plt.errorbar(x, y_measured, yerr=0.5, fmt='.k', label='measured')
plt.legend()
```

**Error tubes** (continuous confidence band) — more readable than individual error bars:

```python
# life_exp is a DataFrame with columns 0.1, 0.5, 0.9 (quantiles per year)
plt.plot(years, life_exp[0.5], '-o', color='gray', label='median')
plt.fill_between(years,
                 life_exp[0.1],
                 life_exp[0.9],
                 color='gray', alpha=0.2, label='10th–90th percentile')
plt.legend()
```

> Fraud/risk: showing model score confidence intervals over time — a rising mean with widening bands signals growing model uncertainty (possibly concept drift).

---

## 6. Plotting from Pandas

Pandas DataFrames have a `.plot` accessor that wraps matplotlib — faster for grouped data you've already prepared with GroupBy.

### 6.1 Setup — GapMinder data

```python
import pandas as pd
df = pd.read_csv("data/gapminder.csv")

# Group by year and continent, compute median life expectancy
life_exp_per_continent = (
    df[['year', 'continent', 'lifeExp']]
    .groupby(['year', 'continent'])
    .median()
    .unstack()
)
# .unstack() pivots continent into columns → shape: (years × continents)
```

### 6.2 Line plots

```python
life_exp_per_continent.plot()   # one line per continent, year on x-axis
```

### 6.3 Bar plots

```python
# Single year
life_exp_per_continent.loc[1957].plot(kind='bar')

# All years, side-by-side
life_exp_per_continent.plot.bar()

# Stacked
life_exp_per_continent.plot.bar(stacked=True)
```

### 6.4 Histograms

```python
df['gdpPercap'].hist()                           # all years
df['gdpPercap'].hist(bins=50)                   # more bins

# Log transform before binning (useful for skewed distributions)
df.loc[df.year==2002, 'gdpPercap'].apply(np.log).hist()
```

> Fraud/risk: transaction amounts are heavily right-skewed — log-transform before histogramming to reveal the full distribution shape rather than just the spike near zero.

### 6.5 Box plots

```python
gdp_per_continent = (
    df[['year', 'continent', 'gdpPercap']]
    .groupby(['year', 'continent'])
    .median()
    .unstack()
)
gdp_per_continent.columns = gdp_per_continent.columns.droplevel(0)

gdp_per_continent.plot.box()
```

### 6.6 Overlapping histograms

```python
gdp_per_continent[['Europe', 'Africa']].plot.hist(alpha=0.5)
plt.xlabel("GDP/Capita")
```

### 6.7 KDE (kernel density estimate) from pandas

```python
gdp_per_continent[['Europe', 'Oceania']].plot.kde()
```

---

## 7. Seaborn

Seaborn is a higher-level statistical visualization library built on matplotlib. Better defaults, designed for DataFrames.

```python
import seaborn as sns
```

### 7.1 KDE plots

```python
europe = data.loc[data.continent == 'Europe', 'gdpPercap']
oceania = data.loc[data.continent == 'Oceania', 'gdpPercap']

sns.kdeplot(europe, shade=True)
sns.kdeplot(oceania, shade=True)
```

### 7.2 Distribution plots (histogram + KDE)

```python
sns.distplot(data.loc[data.continent == 'Europe', 'gdpPercap'])
sns.distplot(data.loc[data.continent == 'Oceania', 'gdpPercap'])
```

### 7.3 Violin plots

Shows distribution shape (KDE) + box plot in one:

```python
plt.figure(figsize=[12, 4])
data['after_2000'] = data.year > 2000
sns.violinplot(x="continent", y="gdpPercap",
               hue='after_2000', data=data, split=True)
```

### 7.4 Pairplot

Scatter matrix — every numeric column vs every other:

```python
sns.pairplot(data.loc[data.continent == 'Europe', ['lifeExp', 'gdpPercap']])
```

### 7.5 Joint KDE plot (2D)

```python
mean = [0, 0]
cov = [[5, 2], [2, 2]]   # correlated 2D Gaussian
samples = np.random.multivariate_normal(mean, cov, 1000)
x = samples[:, 0]
y = samples[:, 1]

sns.jointplot(x=x, y=y, kind="kde")
```

The joint plot shows:
- **Centre**: 2D KDE (density contours)
- **Top margin**: 1D KDE for x
- **Right margin**: 1D KDE for y

> Fraud/risk: plotting two correlated fraud signals (e.g. account age vs listing count) as a 2D KDE reveals where legitimate sellers cluster — anomalies appear outside those contours.

---

## 8. Folium — Interactive Maps

Folium wraps the `leaflet.js` JavaScript library to render interactive maps in Jupyter.

```python
import folium

# Create map centred on a location
m = folium.Map(location=[52.545195, 13.354670], zoom_start=16)
m   # displays inline in Jupyter
```

### 8.1 Adding markers

```python
folium.Marker(
    location=[52.545195, 13.354670],
    popup='Where we are.',
    icon=folium.Icon(icon='cloud')
).add_to(m)
m
```

### 8.2 Real example — Stolpersteine Berlin

Plotting 500 of the brass memorial stones commemorating victims of the Nazi regime:

```python
stolpersteine = pd.read_csv('data/stolpersteine.csv')

m = folium.Map(location=[52.545195, 13.354670], zoom_start=16)
for idx, row in stolpersteine.sample(500).iterrows():
    folium.Marker(
        location=[row['latitude'], row['longitude']],
        popup=row['Name']
    ).add_to(m)
m
```

> Fraud/risk: mapping flagged seller locations for regional pattern detection — fraud rings often cluster geographically. Same pattern: load DataFrame, iterate rows, add markers.

---

## 9. Choosing the Right Plot

| Data + question | Plot type |
|---|---|
| One variable, distribution | Histogram or KDE |
| Two variables, relationship | Scatter plot |
| One variable over time | Line plot |
| Comparing groups | Bar plot or box plot |
| Distribution shape per group | Violin plot |
| All pairs of variables | Pairplot (seaborn) |
| Two correlated variables, density | Joint KDE (seaborn) |
| Geographic data | Folium map |
| Model uncertainty | Error bars or fill_between |

---

## 10. Summary — Key Syntax

```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import folium

# Setup
%matplotlib inline
plt.style.use('ggplot')

# Line plot
plt.plot(x, y, 'r-o')             # format string: color-linestyle-marker
plt.plot(x, y, color='blue', linestyle='dashed')

# Scatter
plt.plot(x, y, 'o')               # no line, circle markers

# Annotations
plt.title("Title")
plt.xlabel("x")
plt.ylabel("y")
plt.legend(["label"])
plt.xlim(0, 10); plt.ylim(-1, 1)

# Error bars
plt.errorbar(x, y, yerr=e, fmt='.k')

# Confidence band
plt.fill_between(x, y_low, y_high, alpha=0.2)

# Subplots (OO API)
fig, ax = plt.subplots(2)
ax[0].plot(x, y)

# Save
fig.savefig('plot.png')

# Pandas plotting
df.plot()                          # line
df.plot.bar()                      # bar
df['col'].hist()                   # histogram
df.plot.box()                      # box plot
df.plot.kde()                      # KDE

# Seaborn
sns.kdeplot(series, shade=True)
sns.distplot(series)               # histogram + KDE
sns.violinplot(x='col', y='col2', data=df)
sns.pairplot(df[['col1','col2']])
sns.jointplot(x=x, y=y, kind='kde')

# Folium
m = folium.Map(location=[lat, lon], zoom_start=12)
folium.Marker(location=[lat, lon], popup='text').add_to(m)
```

---

## 11. Review Quiz

**Q1.** You run `plt.plot([0,1], [3,10], 'r-x')`. What do the three characters in `'r-x'` mean?
<details>
<summary>Answer</summary>

`r` = red color, `-` = solid line, `x` = cross markers at each data point.

</details>

**Q2.** What is the difference between `plt.plot(x, y, 'o')` and `plt.scatter(x, y)`?
<details>
<summary>Answer</summary>

Both produce scatter plots. `plt.plot(x, y, 'o')` uses the line-plot function with no line and circle markers — faster for large datasets. `plt.scatter` supports per-point color and size (via `c=` and `s=` arguments) but is slower.

</details>

**Q3.** You want to plot a line from `(-1, 4)` to `(3, 5)`. Which call is correct?
- A) `plt.plot([-1, 4], [3, 5], 'r-')`
- B) `plt.plot([-1, 3], [4, 5], 'r-')`
<details>
<summary>Answer</summary>

**B.** `plt.plot` takes `(x_values, y_values)` — so x-coords `[-1, 3]` and y-coords `[4, 5]`. Option A plots from `(-1, 3)` to `(4, 5)`.

</details>

**Q4.** `sns.jointplot(x=x, y=y, kind='kde')` shows three things. What are they?
<details>
<summary>Answer</summary>

The 2D KDE density contours in the centre, the 1D KDE for x along the top, and the 1D KDE for y along the right margin.

</details>

**Q5.** Why is a violin plot more informative than a bar chart of group means?
<details>
<summary>Answer</summary>

A bar chart only shows the mean (and optionally error bars). A violin plot shows the full distribution shape — you can see if a group is bimodal, skewed, or has outliers, all of which the mean hides. (Recall Anscombe's Quartet — identical means, very different shapes.)

</details>

**Q6.** You want to plot GDP per capita for 2002 but the distribution is very right-skewed and most countries clump at the low end. What transformation helps before histogramming?
<details>
<summary>Answer</summary>

Log-transform: `df.loc[df.year==2002, 'gdpPercap'].apply(np.log).hist()`. Log-scaling the x-axis spreads out the low-end clump and reveals the full distribution shape.

</details>
