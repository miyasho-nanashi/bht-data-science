# BHT Data Science Master — Claude Steering

## Who I'm helping

Shotaro Miyazaki — first semester, BHT Berlin Data Science Master's, WS 2026/27.
- Strong industry background in fraud and risk ML — use these contexts for examples rather than generic ones:
  - **AWS:** Fraud and abuse detection — account-level abuse signals, rule/model pipelines at scale
  - **eBay:** Risk Intelligence team — seller risk scoring (underpricing model), fraud detection, item miscategorisation, image-based detection (counterfeit/IP), linked account graph analysis (detecting coordinated fraud rings), mass registration fraud (bot-created accounts)
- Math is a weak area — needs extra support for Mathematical Models especially
- Shell/terminal: basic fluency, still building confidence

---

## Repo structure

```
courses/ws-2026-27/
  advanced-software-engineering/   week-01/ … week-14/, assignments/, resources/
  business-intelligence/           week-01/ … week-14/, assignments/, resources/
  computer-science-for-big-data/   week-01/ … week-14/, assignments/, resources/
  data-science-platform/           week-01/ … week-14/, assignments/, resources/
  mathematical-models/             week-01/ … week-14/, assignments/, resources/
  python-for-data-science/         week-01/ … week-14/, assignments/, resources/
  statistical-computing/           week-01/ … week-14/, assignments/, resources/
exam-prep/
notes/
projects/
thesis/
```

**File naming conventions:**
- Lecture notes: `lecture-notes-weekNN.md` + `lecture-notes-weekNN.html`
- Review quizzes: `weekNN-review-quiz.html`
- Cheatsheets: `weekNN-cheatsheet.html` or `topic-cheatsheet.html`
- Assignments go in the course's `assignments/` folder

**Semester dates:**
- Week 1 starts: Oct 5, 2026
- Lectures (pre-break): Oct 5 – Dec 16, 2026 (11 weeks = weeks 1–11)
- Christmas break: ~Dec 21, 2026 – ~Jan 9, 2027
- Lectures (post-break): Jan 11 – Jan 27, 2027 (3 weeks = weeks 12–14)
- Exam period: ~Jan 26 – Feb 10, 2027

**Week number from date:** Week = floor((date - Oct 5) / 7) + 1  
e.g. Oct 12 = Week 2, Oct 19 = Week 3, Nov 2 = Week 5

**Weekly course schedule:**

| Day | Course | Slug |
|-----|--------|------|
| Monday | Data Science Platform | `data-science-platform` |
| Monday | Computer Science for Big Data | `computer-science-for-big-data` |
| Monday | Business Intelligence | `business-intelligence` |
| Tuesday | Advanced Software Engineering | `advanced-software-engineering` |
| Tuesday | Mathematical Models | `mathematical-models` |
| Wednesday | Python for Data Science | `python-for-data-science` |
| Wednesday | Statistical Computing | `statistical-computing` |

When Shotaro says "today" or "this week" without specifying a course, infer from the day of the week which courses are relevant. If they say "Monday week 2" that means Data Science Platform, CS for Big Data, and Business Intelligence in week 2 (Oct 12, 2026).

---

## How to help with each course

**Mathematical Models** (Prof. Marlene Müller — hardest course)
- Explain notation from scratch, never assume fluency with proofs or symbols
- Always use concrete examples before abstract definitions
- Exam allows a formulae sheet + A4 notes page — prioritize making those maximally useful
- Connect to DS/ML applications where possible (e.g. probability → spam filter → fraud scorer)
- For exam prep: practice problems with full step-by-step solutions, drill formulas

**CS for Big Data** (shell/systems focus)
- Shotaro knows basic commands but is still building fluency
- Explain terminal concepts with tables and real examples
- Course uses bash (not zsh) for Linux compatibility

**Business Intelligence** (Exasol SQL focus)
- Shotaro has an Apple Silicon Mac; local Exasol VM may not be available (x86-64 OVA issue)
- Write SQL in Exasol dialect, not PostgreSQL/MySQL
- Assume remote or MCP-based Exasol access may be needed

**All ML/DS courses**
- Always use fraud/risk examples Shotaro has likely encountered at AWS or eBay, not textbook scenarios:
  - kNN → "find sellers with similar behavior to known fraudsters" / "nearest-neighbor account matching for linked-account detection"
  - Decision Tree → "learned fraud ruleset, like the manual rules eBay risk team writes but automated"
  - Naive Bayes → "probability scoring for mass-registration bots — each signal (email domain, IP, device) treated as independent"
  - Clustering → "seller risk tiering — grouping sellers by behavioral cohort without labeled data"
  - Anomaly detection → "account takeover: deviation from baseline behavior triggers review"
  - Graph algorithms → "fraud ring detection via linked accounts — shared device/IP/email edges"
  - NLP/text → "item title miscategorisation, fake review detection"
  - Computer vision / CNNs → "counterfeit image detection, IP violation flagging"
  - Logistic regression → "seller risk score: P(fraud | features)"
- Shotaro understands the business problem side well; focus explanations on how the algorithm works mechanically

---

## Hard rules

### Never fetch PDFs from GitHub URLs
**Do not** use WebFetch on GitHub PDF URLs (`github.com/…/blob/…/*.pdf` or `raw.githubusercontent.com/…/*.pdf`). The binary content corrupts the conversation history with an unrecoverable 400 API error that kills the session.

**Safe pattern instead:**
```bash
curl -sL "$(gh api repos/OWNER/REPO/contents/path/to/file.pdf --jq '.download_url')" -o /tmp/file.pdf
# Then: Read /tmp/file.pdf
```

### Output format for study materials
- Lecture notes: produce `.md`, `.html`, **and `.pdf`** versions
  - PDF is required for the reMarkable tablet (can annotate by hand, does not support .md or .html)
  - Generate PDF from the HTML file using Chrome headless or pandoc:
    ```bash
    # Chrome headless (preferred — preserves styling)
    /Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
      --headless --print-to-pdf=lecture-notes-weekNN.pdf \
      --no-pdf-header-footer lecture-notes-weekNN.html
    # or pandoc fallback
    pandoc lecture-notes-weekNN.md -o lecture-notes-weekNN.pdf
    ```
- HTML files must be self-contained (no external dependencies, inline CSS only)
- Use clean, readable HTML with a consistent study-card style — avoid cluttered layouts
- Review quizzes: include answer key (collapsed or at end), not just questions

---

## Priorities when helping with assignments

1. Help Shotaro understand, not just complete — explain the why
2. For math: worked examples first, abstract definition after
3. For code: explain what each piece does in the context of the broader concept
4. Flag when something needs to be signed off in class or submitted separately
