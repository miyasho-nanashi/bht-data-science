# Python for Data Science — Week 8 Lecture Notes
**Course:** Python for Data Science  
**Lecturer:** Felix Biessmann  
**Date:** Wednesday, November 26, 2026  
**Topic:** Getting Web Data — Web Scraping and REST APIs

---

## 1. Overview

Four ways to get data from the web covered this week:

1. **Reading large file collections** — streaming with `glob` + `itertools`
2. **Tabular data from web pages** — `pd.read_html()` and direct CSV downloads
3. **HTML scraping** — BeautifulSoup for unstructured pages
4. **REST APIs** — `requests` for structured JSON endpoints
5. **Building your own API** — Flask micro-framework

---

## 2. Reading Large File Collections

When data doesn't fit in memory, process it as a **stream** — handle one chunk at a time rather than loading everything at once.

```python
import glob
import os
import itertools

# Find all CSV files in a folder
files = glob.glob(os.path.join("data", "random_numbers", "*.csv"))

# Chain all files into one line iterator — nothing loaded yet
lines = itertools.chain(*map(open, files))

def process_line(line):
    return [int(c) * 2 for c in line.split(",")]

# Process line by line (streaming)
numbers = [process_line(l) for l in lines]
```

| Tool | Purpose |
|---|---|
| `glob.glob(pattern)` | Find all files matching a path pattern |
| `itertools.chain(*iterables)` | Combine multiple iterables into one stream |
| `map(open, files)` | Open each file lazily |

> Fraud/risk: processing a year's worth of transaction log CSVs that are 500GB total — you can't load them all into pandas. Stream each file, compute running aggregates, write results.

---

## 3. Getting Tabular Data from the Web

### 3.1 Downloading CSVs programmatically

```python
import pandas as pd
import urllib
import os

base_url = "https://raw.githubusercontent.com/berlinonline/haeufige-vornamen-berlin/master/data/cleaned/{}/{}.csv"

boroughs = ["mitte", "pankow", "neukoelln", ...]  # 12 Berlin boroughs
years = range(2012, 2019)

all_names = []
for borough in boroughs:
    for year in years:
        url = base_url.format(year, borough)
        filename = os.path.join("data", "vornamen", f"{year}-{borough}.csv")
        urllib.request.urlretrieve(url, filename)        # download the file
        df = pd.read_csv(filename, sep=',')
        df['borough'] = borough
        df['year'] = year
        all_names.append(df)

all_names_df = pd.concat(all_names, sort=True)
```

### 3.2 `pd.read_html()` — scrape tables directly from Wikipedia (or any HTML)

Pandas can parse `<table>` elements directly from a URL:

```python
# Returns a list of DataFrames — one per <table> found on the page
tables = pd.read_html("https://en.wikipedia.org/wiki/Berlin_population_statistics", header=0)

# First table
df = tables[0][:11].set_index('Borough')

# Combine multiple tables and plot
overall = pd.concat(tables[2:5])
overall.Year = overall.Year.str.extract(r'(\d{4})', expand=False)
overall = overall.set_index("Year")
overall.plot()
```

---

## 4. BeautifulSoup — HTML Scraping

`pd.read_html()` only works for `<table>` elements. For arbitrary HTML structure, use **BeautifulSoup**.

```python
from bs4 import BeautifulSoup
```

### 4.1 The DOM Model

HTML is a tree (**Document Object Model**):
- `<html>` → root
  - `<head>` → metadata
  - `<body>` → visible content
    - `<p>`, `<a>`, `<div>`, `<table>`, … → elements

BeautifulSoup lets you navigate and search this tree.

### 4.2 Parsing HTML

```python
html = """
<html><body>
  <p>A paragraph</p>
  <p id="second_paragraph">
    Another paragraph with a <a href="https://example.com">link</a>
  </p>
</body></html>"""

soup = BeautifulSoup(html, 'html.parser')
```

### 4.3 Extracting elements

```python
# Find all <p> tags
paragraphs = soup.find_all('p')

# Extract text
[p.get_text().strip() for p in paragraphs]
# ['A paragraph', 'Another paragraph with a link']

# Find all <a> (links)
links = soup.find_all('a')
links[0].get('href')     # 'https://example.com'

# Find by id attribute
soup.find_all(id="second_paragraph")
[x.get_text().strip() for x in soup.find_all(id="second_paragraph")]
```

| Method | What it does |
|---|---|
| `soup.find_all('p')` | All `<p>` elements |
| `soup.find_all('a')` | All `<a>` (link) elements |
| `soup.find_all(id='foo')` | Elements with `id="foo"` |
| `element.get_text()` | Inner text content |
| `element.get('href')` | Value of an attribute |

### 4.4 Downloading and parsing a real page

```python
import requests

url = "https://de.wikipedia.org/wiki/Beuth_(Lokomotive)"
page = requests.get(url)

soup = BeautifulSoup(page.content, 'html.parser')

# Search paragraphs for mentions of two people
for p in soup.find_all('p'):
    if 'christian peter wilhelm beuth' in p.get_text().lower() \
       and 'borsig' in p.get_text().lower():
        print(p.get_text())
```

### 4.5 HTTP Status Codes

Always check `page.status_code` before processing:

| Code | Type | Meaning |
|---|---|---|
| 2xx | Success | Request received and fulfilled |
| 3xx | Redirect | Follow to new URL |
| 4xx | Client error | Bad request (404 = not found, 403 = forbidden) |
| 5xx | Server error | Server-side failure |

```python
if page.status_code == 200:
    # safe to parse
    soup = BeautifulSoup(page.content, 'html.parser')
```

---

## 5. Scrapy — Crawling Multiple Pages

BeautifulSoup handles a **single page**. **Scrapy** is for **crawling** — following links across many pages automatically.

Scrapy is used when:
- You need to follow pagination links
- You want to extract structured data from many detail pages
- You need rate limiting, retries, and pipeline support

### 5.1 Workflow

1. Browse to website, right-click → **Inspect** (Chrome/Firefox)
2. Find the CSS class or XPath of the elements you want
3. Define a **data model** (Item) with the fields you want to extract
4. Write a **Spider** class that follows links and parses pages
5. Run: `scrapy runspider spider.py -o output.csv -t csv`

### 5.2 Data model

```python
from scrapy.item import Item, Field

class FlatItem(Item):
    url = Field()
    is24qa_flaeche = Field()    # area in m²
    is24qa_kaltmiete = Field()  # base rent
    is24qa_nebenkosten = Field()
    lat = Field()
    lng = Field()
    address = Field()
```

### 5.3 Spider structure

```python
from scrapy.spiders import CrawlSpider, Rule
from scrapy.linkextractors.lxmlhtml import LxmlLinkExtractor

class FlatSpider(CrawlSpider):
    name = "flats"
    start_urls = ["https://www.immobilienscout24.de/..."]
    rules = (
        Rule(LxmlLinkExtractor(restrict_xpaths=(".//*[@id='pager']//a")),
             callback='parse_listings', follow=True),
    )

    def parse_details(self, response):
        item = FlatItem()
        item['url'] = response.url
        for attr in attributes:
            item[attr] = response.css(f'.{attr}::text').get()
        yield item
```

### 5.4 Analysing scraped data

```python
import pandas as pd
flats_df = pd.read_csv('mietwohnungen.csv')

# Clean messy string columns
flats_df['is24qa_kaltmiete'] = (
    flats_df['is24qa_kaltmiete']
    .str.replace('[.€]', '', regex=True)
    .str.replace(',', '.')
    .astype(float)
)
flats_df['is24qa_flaeche'] = (
    flats_df['is24qa_flaeche']
    .str.replace(',', '.')
    .str.extract(r'(\d+[.\d+])')
    .astype(float)
)
flats_df['rent_per_qm'] = flats_df['is24qa_kaltmiete'] / flats_df['is24qa_flaeche']

# Plot vs Mietspiegel benchmarks
flats_df.rent_per_qm[flats_df.rent_per_qm < 50].plot.hist()
plt.plot([5.5, 5.5], [0, 2000], 'k--', label='10% Percentile Mietspiegel')
plt.plot([7.5, 7.5], [0, 2000], 'k:',  label='50% Percentile Mietspiegel')
plt.plot([10,  10],  [0, 2000], 'k-.', label='90% Percentile Mietspiegel')
plt.legend()
plt.xlabel("Rent in Euro per m²")
```

---

## 6. Legal Aspects of Scraping

Short version: **scraping is usually legal for research if you don't circumvent technical barriers.**

Key points under **German law**:
- Website data is protected by **Database Producer Right** (Datenbankherstellerrecht)
- BUT: downloading only a **minor part** (BGH ruling: ≤10%) is generally legal
- **Non-commercial research** gets more latitude: up to **75%** of a database can be downloaded (copyright science barrier — *Schranke*)
- Since 2018: **Text and Data Mining (TDM) barrier** explicitly allows automated downloading for non-commercial research
- **Do not distribute** downloaded data

> Fraud/risk parallel: eBay's seller data is similarly protected — scraping competitor platforms for price benchmarking has real legal exposure. The same TDM exception would apply to academic fraud research using public platform data.

---

## 7. REST APIs

**REST (Representational State Transfer)** is the standard for web data APIs. You make HTTP requests to structured URLs and get back JSON.

### 7.1 Making API requests with `requests`

```python
import requests

def get_air_quality(city, token):
    url = f'http://api.waqi.info/feed/{city}/?token={token}'
    r = requests.get(url)
    if r.status_code == 200:
        return r.json()['data']

data = get_air_quality('berlin', token='YOUR_TOKEN')
```

### 7.2 Key `requests` methods

```python
r = requests.get(url)              # GET — fetch data
r = requests.post(url, json=data)  # POST — send data

r.status_code    # 200 = OK
r.json()         # parse JSON response body
r.content        # raw bytes
r.text           # decoded string
```

> API vs scraping: APIs give you **structured JSON** — no HTML parsing needed. Rate limits and authentication tokens apply. Prefer APIs over scraping when available.

---

## 8. Building a REST API with Flask

**Flask** is a minimal Python web framework. Use it to expose your own data or model as an API.

### 8.1 Minimal Flask API

```python
# newsapi.py
from flask import Flask, jsonify
import json

app = Flask(__name__)
news = json.load(open('news.json'))

@app.route('/newsapi/<newspaper_id>')
def get_news_by_newspaper(newspaper_id):
    return jsonify(news.get(newspaper_id, {}))

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5001)
```

Run with: `python newsapi.py`  
Access: `http://localhost:5001/newsapi/zeit`

### 8.2 Key Flask concepts

| Concept | Explanation |
|---|---|
| `@app.route('/path')` | Bind a URL path to a function |
| `<newspaper_id>` | URL parameter — passed as function argument |
| `jsonify(data)` | Convert Python dict/list to JSON response |
| `app.run(host, port)` | Start the server |

> Fraud/risk: at eBay, internal risk scores were exposed as Flask APIs — the buyer-facing app calls `/risk/seller/<id>` and gets back `{score: 0.87, tier: "high"}`. Same pattern.

---

## 9. Summary — When to Use What

| Situation | Tool |
|---|---|
| Data too large for memory | `glob` + `itertools.chain` (streaming) |
| Data in a `<table>` on a webpage | `pd.read_html(url)` |
| Arbitrary HTML elements on one page | `BeautifulSoup` |
| Many pages with pagination / links | `scrapy` |
| Structured JSON from an API | `requests` |
| Expose your own model/data as an API | `Flask` |

---

## 10. Key Syntax Summary

```python
# Large files — streaming
import glob, itertools
files = glob.glob("data/*.csv")
lines = itertools.chain(*map(open, files))

# Pandas from URL table
pd.read_html("https://en.wikipedia.org/wiki/Page", header=0)

# Download file
urllib.request.urlretrieve(url, local_path)

# BeautifulSoup
from bs4 import BeautifulSoup
soup = BeautifulSoup(html_string, 'html.parser')
soup.find_all('p')               # all <p> tags
soup.find_all('a')               # all links
soup.find_all(id='my-id')        # by id attribute
element.get_text().strip()       # inner text
element.get('href')              # attribute value

# requests
import requests
r = requests.get(url)
r.status_code                    # 200 = OK
r.json()                         # parse JSON body

# Flask
from flask import Flask, jsonify
app = Flask(__name__)

@app.route('/api/<param>')
def handler(param):
    return jsonify({'result': param})

app.run(host='0.0.0.0', port=5001)

# Scrapy (command line)
# scrapy runspider spider.py -o output.csv -t csv -L WARN
```

---

## 11. Review Quiz

**Q1.** You have 500 CSV files totalling 300GB. Why is `itertools.chain(*map(open, files))` better than loading them all into pandas at once?
<details>
<summary>Answer</summary>

`itertools.chain` creates a lazy iterator — it reads one line at a time without loading any file fully into memory. Loading 300GB into pandas would require 300GB+ of RAM and crash on most machines.

</details>

**Q2.** `pd.read_html(url)` returns a list. Why a list, not a single DataFrame?
<details>
<summary>Answer</summary>

A webpage can contain multiple `<table>` elements. `read_html` returns one DataFrame per table found. You pick the one you want with `tables[0]`, `tables[1]`, etc.

</details>

**Q3.** What is the difference between `BeautifulSoup` and `scrapy`?
<details>
<summary>Answer</summary>

BeautifulSoup parses a **single HTML page** you've already downloaded. Scrapy is a full **crawling framework** — it follows links across many pages, handles pagination, retries, and rate limiting automatically.

</details>

**Q4.** `requests.get(url)` returns a response object. How do you check if the request succeeded, and how do you parse a JSON response body?
<details>
<summary>Answer</summary>

```python
r = requests.get(url)
if r.status_code == 200:    # 200 = OK
    data = r.json()         # parse JSON body into dict/list
```

</details>

**Q5.** Under German law, is scraping a commercial website's data for non-commercial academic research legal?
<details>
<summary>Answer</summary>

Generally yes, within limits. The 2018 Text and Data Mining (TDM) barrier explicitly permits automated downloading for non-commercial research. BGH case law also allows downloading up to ~10% of a database without infringement. You may not distribute the downloaded data.

</details>

**Q6.** What does `@app.route('/api/<city>')` do in Flask?
<details>
<summary>Answer</summary>

It registers a URL pattern — any request to `/api/berlin` or `/api/paris` etc. will call the decorated function, with the matched part (`'berlin'`) passed as the `city` argument.

</details>
