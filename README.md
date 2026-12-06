# Reducing Early-Life Customer Churn

**Capstone Project, Week 8: Real-World Business Analysis**
End-to-end analysis of 500 subscription customers: from raw data to insights, recommendations and an implementation plan.

| | |
|---|---|
| **Author** | Shibnath |
| **Dataset** | `customer_churn.csv`, 500 customers, 9 fields |
| **Tools** | Python, pandas, NumPy, SciPy, statsmodels, scikit-learn, Matplotlib, seaborn, Jupyter, pytest |
| **Deliverables** | Executive summary, technical report, 15-slide deck, notebooks, portfolio page |

---

## 1. Project overview

### Business problem
A subscription business loses about 1 in 10 customers. The questions asked:

1. **When** do customers leave?
2. **Who** is at risk, and which factors drive it?
3. **What** should the business do, and what is it worth?

### Objectives and success metrics

| Metric | Baseline | Target (2 quarters) |
|---|---|---|
| First-year churn rate | 63.1% | 47% or lower |
| Overall churn rate | 10.6% | 8% or lower |
| New customers on month-to-month contracts | 42% | 25% or lower |
| Monthly revenue lost to churn | 12.1% of MRR | Reduce by 25% or more |

### Headline findings
- **Churn is a first-year problem.** 53 of 84 first-year customers churned (63%). Of the 416 customers with more than 12 months of tenure, **none** churned.
- **Contract type is the biggest lever.** All 35 first-year month-to-month customers churned, versus 31% on one-year and 43% on two-year contracts (chi-square p < 0.001, Cramér's V = 0.65).
- **Price compounds the risk.** First-year churn is 78% above 90 a month and 37% at or below. Committed customers paying 90 or less: 0 of 19 churned.
- **Payment method, paperless billing and senior status are not significant**, so they are poor targeting criteria.
- **Revenue at stake:** churn removes **6,878 of 56,818** monthly revenue (12.1%), or **82,536 per year**.

> Currency units are not specified in the source data, so amounts are given in the data's own units.

### Recommendations
1. **Move new customers off month-to-month** with a 12-month incentive in days 30 to 60.
2. **Fix price-to-value for newcomers** paying above about 90 a month (plan right-sizing, bundles, time-limited intro discount).
3. **Run a first-year lifecycle programme**: contact at months 1, 3, 6 and 9 to 10 (96% of churn happens by month 10).
4. **Fix the data foundation**: audit `TotalCharges`, record churn date and reason.

Illustrative impact: saving 25% of churners protects about 20,600 per year and lowers overall churn to about 8.0%. Full 4-phase implementation plan: technical report, section 9.

---

## 2. Repository structure

```
capstone-business-analysis/
├── README.md                     <- you are here
├── requirements.txt              <- Python dependencies
├── run_pipeline.py               <- re-runs everything end to end
├── capstone_analysis.ipynb       <- complete analysis in one notebook
├── data/
│   ├── raw_data.csv              <- original customer_churn.csv (500 rows)
│   ├── cleaned_data.csv          <- output of notebook 1
│   ├── data_dictionary.md        <- column definitions
│   └── supplementary/            <- sales_data.csv, house_prices.csv (not used: < 500 rows)
├── notebooks/
│   ├── 1_data_cleaning.ipynb     <- quality checks, cleaning, feature engineering
│   ├── 2_eda.ipynb               <- exploratory analysis and visualisations
│   └── 3_analysis.ipynb          <- statistics, modelling, revenue impact
├── reports/
│   ├── executive_summary.pdf     <- 1 page
│   ├── technical_report.pdf      <- 8 pages
│   ├── results.json              <- every reported number, written by notebook 3
│   └── figures/                  <- 12 charts (PNG)
├── presentation/
│   └── business_presentation.pptx   <- 15 slides (+ PDF copy)
├── portfolio/
│   └── index.html                <- portfolio page
├── src/
│   └── build_pdf_reports.py      <- generates the two PDFs from results.json
├── tests/
│   └── test_data_quality.py      <- 14 validation tests
├── docs/
│   └── test_results.txt          <- saved pytest output
└── screenshots/                  <- slide and report previews
```

---

## 3. Setup instructions

**Requirements:** Python 3.10 or newer.

```bash
# 1. Clone and enter the project
git clone <your-repo-url>
cd capstone-business-analysis

# 2. Create and activate a virtual environment
python -m venv .venv
# Windows (PowerShell):  .venv\Scripts\Activate.ps1
# Windows (cmd):         .venv\Scripts\activate.bat
# macOS / Linux:         source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Run
```bash
# Option A: re-run everything (notebooks -> PDFs -> tests), about 40 seconds
python run_pipeline.py

# Option B: explore interactively
jupyter notebook capstone_analysis.ipynb
```

Run the notebooks in order (1, 2, 3) if you use them separately: each one reads the previous one's output. They work from either the repo root or `notebooks/`.

---

## 4. Code structure and method

| Stage | Notebook | What it does |
|---|---|---|
| Clean | `1_data_cleaning` | Dataset selection, quality checks, TotalCharges reconciliation, outlier screen, feature engineering, save `cleaned_data.csv` |
| Explore | `2_eda` | Churn overview, distributions, churn by attribute, tenure cohorts, price, correlations, contract x price heatmap |
| Analyse | `3_analysis` | Four techniques (below), scenarios, writes `results.json` |

### Four analysis techniques

| # | Technique | Question | Result |
|---|---|---|---|
| A | **Cohort / retention analysis** (Wilson CIs) | When does churn happen? | 63% in year 1, 0% after; median churn month 6 |
| B | **Hypothesis testing** (chi-square + Cramér's V, Bonferroni; Welch t; Mann-Whitney) | Which differences are real? | Contract (p < 0.001) and price (p = 0.001) significant; payment, billing, age group not |
| C | **Predictive modelling** (logistic regression, odds ratios, 5-fold and repeated CV, depth-2 decision tree) | What drives churn; can we flag risk? | Model B (first-year, no tenure) CV AUC 0.92 |
| D | **Segmentation and revenue-at-risk scenarios** | Where is the money? | 62% of lost revenue is first-year month-to-month |

### Data quality
No missing values, duplicates, invalid flags or IQR outliers. **One material issue:** `TotalCharges` matches `Tenure x MonthlyCharges` (within 10%) for only 6.4% of rows, so it was **excluded from all analysis**, flagged in the cleaned file, and reported as a billing-data audit item.

### Modelling caution
For churned customers, `Tenure` is the month they left, so tenure and churn are linked by construction. Model A (all customers, hold-out AUC 0.99) is explanatory only; **Model B** drops tenure and uses only information available at the point of intervention.

---

## 5. Visual documentation

| | |
|---|---|
| ![Executive summary](screenshots/executive_summary.png) | ![Slide 6](screenshots/slide_06.png) |
| One-page executive summary | The first-year cliff |
| ![Slide 7](screenshots/slide_07.png) | ![Slide 8](screenshots/slide_08.png) |
| Contract is the lever | Contract x price |

All 12 charts are in [`reports/figures/`](reports/figures/).

![Churn by tenure](reports/figures/05_churn_by_tenure.png)

---

## 6. Testing evidence

`pytest` runs 14 tests covering data quality (size, columns, missing values, duplicates, ranges), cleaning logic (row preservation, engineered features, labels) and **consistency of reported results with the data** (headline numbers, "all churn is first-year", scenario arithmetic, 5+ figures exist).

```
============================== 14 passed in 0.34s ==============================
```

Full output: [`docs/test_results.txt`](docs/test_results.txt). Run them yourself with `pytest -v`.

Reproducibility: random seeds fixed at 42; `python run_pipeline.py` regenerates all outputs from `data/raw_data.csv`.

---

## 7. Limitations

- Only 84 first-year customers, so confidence intervals are wide (e.g. one-year-contract churn 31%, 95% CI 17% to 50%).
- Snapshot data with no dates: tenure and churn are linked by construction; no survival analysis is possible.
- Association, not causation: pilot with control groups before scaling.
- The patterns (zero churn after month 12; 100% churn for first-year month-to-month) are unusually sharp for real-world data and should be confirmed against the business's own records.

---

## 8. Capstone requirements checklist

| Requirement | Status |
|---|---|
| Dataset of 500+ rows | 500 rows |
| At least 3 analysis techniques | 4 (cohort, hypothesis tests, modelling, segmentation) |
| 5+ professional visualisations | 12 |
| Complete documentation | README, data dictionary, technical report, notebooks |
| Business implementation plan | Technical report section 9; slides 12 to 14 |
| Executive summary (1 page) | `reports/executive_summary.pdf` |
| Technical report (5 to 10 pages) | `reports/technical_report.pdf` (8 pages) |
| Presentation (10 to 15 slides) | `presentation/business_presentation.pptx` (15 slides) |
| Portfolio page | `portfolio/index.html` |
| requirements.txt | included |
