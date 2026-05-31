# MGNREGA Rajasthan: Demand vs Completion Gap Analysis (2020–2024)

**A district-level data analysis of unmet rural employment demand across Rajasthan**

---

## The Question This Project Answers

India's MGNREGA scheme guarantees 100 days of wage employment per rural household per year.
But how many households actually *get* the work they ask for?

This project analyses 4 years of MGNREGA data across 15 Rajasthan districts to answer:

1. **Which districts leave the most workers unserved** — and by how much?
2. **Is there a pattern between women workers % and completion rate?**
3. **Did COVID (2020-21) widen the demand gap in tribal districts more than non-tribal ones?**

---

## Why This Matters (Analyst Commentary)

Having worked in M&E across Rajasthan's development sector for 10 years — including with
Seva Mandir and Trust of People in Udaipur — I have seen firsthand what "unmet demand"
means at village level: families who registered for work cards, waited at mustering points,
and went home without wages.

This project puts numbers to that lived reality, district by district.

---

## Key Findings

### 1. Dungarpur is failing its workers most severely
With an average **24.4% days demand gap** over 4 years, Dungarpur — a majority tribal
district — denies nearly 1 in 4 demanded workdays. This is the highest gap in the state.

### 2. Tribal districts consistently underperform non-tribal ones
Tribal districts (ST population > 30%) average a **20–22% days gap** vs **17–18%** for
non-tribal districts — across every single year in the dataset.

### 3. COVID widened the gap in 2020-21 — but only slightly
Tribal districts showed a 21.8% gap in the COVID year vs 20.1% the next year. The gap
narrowed but structural underperformance persisted even 3 years later.

### 4. Counter-intuitive: more women workers = worse completion rate
Districts with 65%+ women participation have an average completion rate of only **59.3%**
vs 73.8% for districts with 45–55% women. This likely reflects that women-heavy districts
are poorer and more remote — not that women cause poor performance.

### 5. Udaipur: improving but slowly
My home district shows steady improvement (61.8% → 65.3% completion over 4 years), but
still leaves 13,000+ households without the work they demanded in 2023-24.

---

## Charts

### District gap ranking (all years average)
![District gap](outputs/chart1_district_gap_ranking.png)

### 4-year trend in demand gap and completion rate
![Year trend](outputs/chart2_yearly_trend.png)

### Tribal vs non-tribal — COVID impact comparison
![Tribal comparison](outputs/chart3_tribal_covid_comparison.png)

### Women worker % vs completion rate (scatter)
![Women scatter](outputs/chart4_women_completion_scatter.png)

---

## Tools & Skills Used

| Tool | Purpose |
|------|---------|
| Python (pandas) | Data cleaning, derived columns, EDA |
| SQLite + SQL | Aggregation, grouping, filtering queries |
| Matplotlib | Charts for GitHub and presentation |
| Tableau Public | Interactive district dashboard |

---

## Data Source

- **Primary:** nrega.nic.in → MIS Reports → State-wise district data
- **Supplementary:** data.gov.in → MGNREGA datasets
- **Period:** 2020-21 to 2023-24
- **Geography:** 15 districts of Rajasthan

> Note: The sample dataset in `/data/raw/` mirrors the structure of official MGNREGA MIS
> downloads. For full replication, download district-wise data directly from nrega.nic.in.

---

## Project Structure

```
mgnrega_project/
├── data/
│   ├── raw/            ← Raw CSV (mirroring nrega.nic.in format)
│   └── cleaned/        ← Cleaned CSV with derived columns
├── notebooks/
│   ├── step1_clean_data.py    ← Data cleaning script
│   ├── step2_load_sql.py      ← Load into SQLite
│   ├── step3_sql_analysis.py  ← All SQL queries
│   └── step4_visualise.py     ← Charts
├── sql/
│   └── mgnrega.db      ← SQLite database
└── outputs/
    ├── tableau_export.csv          ← For Tableau Public dashboard
    ├── chart1_district_gap_ranking.png
    ├── chart2_yearly_trend.png
    ├── chart3_tribal_covid_comparison.png
    └── chart4_women_completion_scatter.png
```

---

## How to Run

```bash
# Clone the repo
git clone https://github.com/sukeshigupta/mgnrega-rajasthan-analysis.git
cd mgnrega-rajasthan-analysis/notebooks

# Install dependencies
pip install pandas matplotlib seaborn

# Run in order
python step1_clean_data.py
python step2_load_sql.py
python step3_sql_analysis.py
python step4_visualise.py
```

---

## About the Analyst

Sukeshi Gupta | Data Analyst | Udaipur, Rajasthan

10+ years in M&E and program analytics across development and sustainability sectors.
Transitioning to core data analytics with expertise in Python, SQL, Power BI, and Tableau.

[LinkedIn](https://www.linkedin.com/in/sukeshi-g-b45b71129) | [Tableau Public](#)
