# Statistical Computing — Week 1 Lecture Notes
**Course:** Statistical Computing
**Lecturer:** Ulrike Grömping, Room A234
**Schedule:** Lectures Wed 14:15, Exercises Wed 16:00 (every other week, even weeks)
**Institution:** BHT Berlin, Master Data Science, WiSe 2026/27
**Online:** Big Blue Button (discouraged except if abroad)

---

## Assessment
- **90-minute written exam** (in-person only)
- **Up to 8 bonus points** from other activities — valid for either exam period, not future semesters
- **First exam period:** Feb 3rd, 14:15
- **Second exam period:** 16–31 March (tbd)
- Prerequisite for exam participation (students admitted in past semesters are exempt)
- A passed exam cannot be repeated; if you fail period 1 you can retry in period 2 (counts as 2nd attempt)

---

## Course Goals
- Introduction to **statistics** (core focus of lectures)
- Familiarization with **R** as a tool for statistical computing (focus of exercises)
- Exercises encourage self-study of R beyond what's covered in lecture

**Reading:** Hands-On Programming with R — https://rstudio-education.github.io/hopr/

---

## Tools
- **R + RStudio** — already installed (also used in Mathematical Models)
- R package used in Week 1: `Ternary`

---

## Week 1 Content

Week 1 was mostly an orientation session. The main activity was a **class survey** visualized as ternary (triangle) plots using R.

### Class Survey — Three Ternary Plots
The lecturer collected data from students on:
1. **Focus of your interests** — Job / Math-Stats / Computing triangle
2. **Your relative competencies** — same three axes
3. **Your relative R/Python/Other skills** — R / Python / Other-None triangle

Results visualized in `Triangles2026.pdf` using the `Ternary` R package.

### R Code Shown in Class
`CodeForCreatingTernaryPlotFromData.R` — full script used to generate the plots:
- Reads 3 CSV files (survey data)
- Handles NA values (treated as 0 for ternary plots)
- Produces a PDF with all 3 triangle plots

Key R concepts demonstrated:
- `require(Ternary)` — load a package
- `read.csv("filename.csv")` — read data from CSV
- `summary(dat)` — inspect data
- `which(is.na(...))` — find NA values
- `dat$col[which(...)] <- 0` — replace NAs with 0
- `cairo_pdf(filename="output.pdf")` / `dev.off()` — save plot to PDF
- Custom function definition with `function(dat, pick, ...)`

---

## Files in This Folder

| File | Description |
|---|---|
| `CodeForCreatingTernaryPlotFromData.R` | R script for ternary plots from survey data |
| `Triangles2026.pdf` | Output: class survey ternary plots |
| `Focus of your interests_.csv` | Survey data |
| `Your relative competencies.csv` | Survey data |
| `Your relative R  Python  Other-none skills.csv` | Survey data |
| `RIntro_withMarkdown.Rmd` | R intro reference material (from prior years) |
| `RIntro_withMarkdown_*.pdf` | PDF versions of R intro (2021 editions) |
| `Reshaping.Rmd` / `Reshaping.pdf` | Data reshaping in R reference |
| `CategoricalDescribe.pdf` | Reference: describing categorical data |
| `CategoricalEstimateAndTest.pdf` | Reference: estimation and testing for categorical data |
| `EstimationAndTesting.pdf` | Reference: estimation and testing (general) |
| `base-r-data-manip_Cheat_Sheet.pdf` | Base R data manipulation cheat sheet |
| `Fuel.Rda` / `MeasurePD_VI.RData` | R data files (datasets for exercises) |

---

## Notes
- Week 1 was light on new material — real lecture content starts from week 2
- R is already installed (RStudio used for Mathematical Models too)
- The reference PDFs uploaded are course resources for the whole semester, not just week 1
