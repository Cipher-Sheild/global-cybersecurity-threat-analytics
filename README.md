# Global Cybersecurity Threat Intelligence & Risk Analytics

[![Tableau](https://img.shields.io/badge/Tableau-9%20Dashboards%20%7C%2030%20Worksheets-E97627?logo=tableau&logoColor=white)](tableau/Cybersecurity_Repaired.twbx)
[![Python](https://img.shields.io/badge/Python-3.x%20Stdlib%20EDA-3776AB?logo=python&logoColor=white)](scripts/eda_statistical_analysis.py)
[![Dataset](https://img.shields.io/badge/Dataset-3%2C000%20Incidents%20(2015--2024)-0A66C2)](data/Global_Cybersecurity_Threats_2015-2024.csv)

An end-to-end **Data Science & Business Intelligence** analytics project examining **3,000 global cybersecurity incidents from 2015 to 2024** across 10 countries, 6 attack vectors, and 7 target industries. It combines **Python statistical diagnostics** (distribution profiling, correlation, chi-square uniformity, and one-way ANOVA) with a **9-dashboard, 30-worksheet interactive Tableau suite** built for executive reporting and risk prioritization.

![Comprehensive Cybersecurity Risk Intelligence](assets/screenshots/overview.png)

---

## Executive KPI Summary (2015–2024)

| KPI | Tableau Formula | Full-Dataset Result | Interpretation Note |
| --- | --- | --- | --- |
| **Total Incidents** | `COUNT([Country])` | **3,000** | 1 row = 1 recorded incident (`Country` has 0 nulls) |
| **Total Financial Loss** | `SUM([Financial Loss (in Million $)])` | **$151,478.91M** (~$151.48B) | Mean `$50.49M` \| Median `$50.80M` per incident |
| **Total Affected Users** | `SUM([Number of Affected Users])` | **1,514,052,409** | Summed across incidents (not deduplicated individuals) |
| **Avg Resolution Time** | `AVG([Incident Resolution Time (in Hours)])` | **36.48 hours** (`36.476`) | Median `37.00 hours` \| Range `1–72 hours` |

---

## Dataset Schema & Coverage

Source: [`data/Global_Cybersecurity_Threats_2015-2024.csv`](data/Global_Cybersecurity_Threats_2015-2024.csv) (`3,000` rows, `10` columns, `0` missing cells, `0` duplicate rows).

| Field | Role | Coverage / Range |
| --- | --- | --- |
| `Country` | Geographic Dimension | 10 countries: Australia, Brazil, China, France, Germany, India, Japan, Russia, UK, USA |
| `Year` | Temporal Dimension | 10 years: 2015–2024 |
| `Attack Type` | Categorical Dimension | 6 vectors: DDoS, Malware, Man-in-the-Middle, Phishing, Ransomware, SQL Injection |
| `Target Industry` | Categorical Dimension | 7 sectors: Banking, Education, Government, Healthcare, IT, Retail, Telecommunications |
| `Attack Source` | Categorical Dimension | 4 sources: Hacker Group, Insider, Nation-state, Unknown |
| `Security Vulnerability Type` | Categorical Dimension | 4 weaknesses: Social Engineering, Unpatched Software, Weak Passwords, Zero-day |
| `Defense Mechanism Used` | Categorical Dimension | 5 controls: AI-based Detection, Antivirus, Encryption, Firewall, VPN |
| `Financial Loss (in Million $)` | Numeric Measure | `$0.50M` – `$99.99M` (mean `$50.49M`, std `$28.79M`) |
| `Number of Affected Users` | Numeric Measure | `424` – `999,635` (mean `504,684`, std `289,944`) |
| `Incident Resolution Time (in Hours)` | Numeric Measure | `1` – `72` hrs (mean `36.48` hrs, std `20.57` hrs) |

---

## Key Analytical & Statistical Findings

### 1. Volume, Financial Exposure & Top Segments
- **Most Frequent Attack Vectors**: **DDoS** leads with `531` incidents (`17.70%`, `$27,630.92M`), closely followed by **Phishing** with `529` incidents (`17.63%`, `$26,693.29M`) and **SQL Injection** (`503` incidents, `16.77%`).
- **Highest Aggregate Industry Loss**: **IT** accounts for `$24,809.83M` across `478` incidents (`15.93%`), followed by **Banking** (`$22,772.39M`, `445` incidents) and **Government** (`$21,205.33M`, `403` incidents).
- **Highest Aggregate Country Loss**: **UK** records `$16,502.99M` (`321` incidents), followed by **Germany** (`$15,793.24M`, `291` incidents) and **Brazil** (`$15,782.62M`, `310` incidents).
- **Top Industry × Attack Combinations (by custom `Risk Score = SUM(Loss) × COUNT`)**:
  1. **Banking × Phishing**: `96` incidents | `$5,145.85M` loss | Risk Score `494,001.60`
  2. **IT × DDoS**: `91` incidents | `$4,718.88M` loss | Risk Score `429,418.08`
  3. **Retail × Phishing**: `89` incidents | `$4,429.27M` loss | Risk Score `394,205.03`
- **Year-over-Year Volatility**: Annual volume fluctuated from a low of `263` incidents in 2019 (`-15.16%` YoY) to `315` in 2020 (`+19.77%` YoY), peaking at `319` in 2017 and `318` in 2022 before dipping `-5.08%` in 2024 (`299` incidents).

### 2. Data Science Diagnostics (Why Visual Patterns Must Be Qualified)
Running [`scripts/eda_statistical_analysis.py`](scripts/eda_statistical_analysis.py) reveals crucial statistical properties of the dataset:

- **Near-Zero Linear Correlation Between Severity Metrics**:
  - `Affected Users` vs `Financial Loss`: **r = 0.001787**
  - `Resolution Time` vs `Financial Loss`: **r = -0.012671**
  - `Affected Users` vs `Resolution Time`: **r = 0.005893**
- **Uniform Distribution Signatures Across Measures & Categories**:
  - Continuous measures closely match uniform bounds (`Financial Loss`: `Q1=$25.75M`, `Median=$50.80M`, `Q3=$75.63M`; `Resolution Time`: `Q1=19h`, `Median=37h`, `Q3=55h`).
  - Chi-square tests across all 7 categorical dimensions show near-uniform sampling (e.g., `Defense Mechanism Used` χ² = 2.510, df = 4; `Security Vulnerability Type` χ² = 2.371, df = 3; `Country` χ² = 4.333, df = 9).
- **No Significant Group Mean Separation (One-Way ANOVA)**:
  - Average `Financial Loss` and `Resolution Time` vary minimally across categories (`Attack Type` Loss F = 0.625; `Defense Mechanism` Resolution Time F = 0.269; `Target Industry` Loss F = 1.378).
  - **Takeaway**: Faster or slower observed resolution times by defense mechanism (e.g., Firewall `35.72h` vs VPN `36.86h`) are **descriptive sample differences**, not causal proof that one control outperforms another.

---

## Tableau Dashboard Showcase (9 Dashboards)

The packaged workbook [`tableau/Cybersecurity_Repaired.twbx`](tableau/Cybersecurity_Repaired.twbx) contains **30 worksheets** (`7` preserved exploratory sheets + `23` structured analysis sheets) arranged across **8 compact desktop dashboards (`1360 × 900`)** and **1 full-portfolio report (`1440 × 4860`)**.

### 1. Executive Risk Overview
Headline KPIs, global geographic exposure map, and annual YoY incident growth trajectory.
![Executive Risk Overview](assets/screenshots/executive-risk-overview.png)

### 2. Interactive Threat Dashboard
Multi-view exploratory workspace with **Country**, **Attack Type**, and **Target Industry** on-select filter actions plus Year/Attack Type controls.
![Interactive Threat Dashboard](assets/screenshots/threats.png)

### 3. Industry Risk Analysis
Industry treemap (sized by incidents, colored by financial loss), Industry × Attack Type loss matrix, custom Risk Score matrix, and per-sector financial loss box plots.
![Industry Risk Analysis](assets/screenshots/industry.png)

### 4. Emerging Trends Observatory
Category-level and country-level YoY momentum paired with absolute annual incident volume, financial loss trend, and an Attack Type × Year frequency heatmap.
![Emerging Trends Observatory](assets/screenshots/trends.png)

### 5. Impact and Response Analysis
Incident-level severity scatter plots (`Affected Users` vs `Financial Loss`, `Resolution Time` vs `Financial Loss`), industry box plots, and average resolution duration by sector.
![Impact and Response Analysis](assets/screenshots/impact.png)

### 6. Sources and Defense Analysis
Attack source frequency (`Nation-state`: 794, `Unknown`: 768, `Insider`: 752, `Hacker Group`: 686), financial exposure by vulnerability type (`Zero-day`: `$39,548.54M`), defense resolution times, and country loss rankings.
![Sources and Defense Analysis](assets/screenshots/defense.png)

### 7. Attack Evolution Analysis
Focused breakdown of attack-vector totals and year-by-year concentration hotspots.
![Attack Evolution Analysis](assets/screenshots/evolution.png)

<details>
<summary><strong>8. View Complete Analytical Report (Long-Form 1440 × 4860 Appendix)</strong></summary>

![Complete Analytical Report](assets/screenshots/complete-report.png)

</details>

---

## Tableau Calculated Fields & Logic

| Calculation | Formula | Purpose & Caveats |
| --- | --- | --- |
| **YoY Incident Growth** | `IF ISNULL(LOOKUP(COUNT([Country]), -1)) OR LOOKUP(COUNT([Country]), -1) = 0 THEN NULL ELSE (COUNT([Country]) - LOOKUP(COUNT([Country]), -1)) / ABS(LOOKUP(COUNT([Country]), -1)) END` | Evaluates annual relative change (`Year` ascending). First year is blank; keep contiguous years selected due to Tableau's order of operations. |
| **Incident Share** | `COUNT([Country]) / TOTAL(COUNT([Country]))` | Percentage share within the active filter partition. |
| **Risk Score** | `SUM([Financial Loss (in Million $)]) * COUNT([Country])` | Custom exploratory prioritization index combining cumulative loss and frequency (weights volume twice; not a CVSS score or probability). |
| **Risk Rank** | `RANK_DENSE([Risk Score], "desc")` | Ranks Industry × Attack Type cells within the active view. |
| **Average Loss per Incident** | `AVG([Financial Loss (in Million $)])` | Stored mean financial loss per record. |
| **Loss per Affected User USD** | `SUM([Financial Loss (in Million $)]) * 1000000 / SUM([Number of Affected Users])` | Exploratory ratio converting `$M` to USD per reported user impact. |

---

## Repository Structure

```text
global-cybersecurity-threat-analytics/
├── README.md                                  # Project overview, DS insights & dashboard showcase
├── .gitignore
├── data/
│   └── Global_Cybersecurity_Threats_2015-2024.csv   # 3,000-row incident dataset
├── tableau/
│   └── Cybersecurity_Repaired.twbx                  # Final 30-sheet, 9-dashboard packaged workbook
├── scripts/
│   └── eda_statistical_analysis.py                  # Reproducible Python EDA & statistical tests (stdlib)
├── assets/
│   └── screenshots/                                 # Static PNG exports from Tableau
└── docs/
    └── Tableau_Cybersecurity_Project_Report.pdf     # Technical summary & troubleshooting report
```

---

## How to Reproduce

### 1. Run Python EDA & Statistical Validation
No external dependencies required (uses Python 3 standard library):
```bash
python scripts/eda_statistical_analysis.py
```

### 2. Explore the Interactive Tableau Dashboards
1. Open [`tableau/Cybersecurity_Repaired.twbx`](tableau/Cybersecurity_Repaired.twbx) in **Tableau Desktop** or **Tableau Public** (the CSV is already embedded inside the `.twbx`).
2. Switch between the 9 dashboards using the bottom workbook tabs.
3. On **Interactive Threat Dashboard**, click any country on the map, attack bar, or industry treemap block to cross-filter connected charts; click again to clear.

---

## Methodological Limitations
- **Data Provenance**: Dataset origin, collection methodology, and whether records are synthetic or real-world incidents are unverified; results describe the supplied 3,000-record sample rather than global cybercrime prevalence.
- **No Deduplication of Affected Users**: `SUM(Number of Affected Users)` aggregates reported counts per incident rather than unique individuals.
- **Workbook Repair Note**: An earlier revision (`Cybersecurity_Reviewed_Final`) included 64 custom dashboard navigation buttons that triggered Tableau Cloud HTTP 500 errors; [`tableau/Cybersecurity_Repaired.twbx`](tableau/Cybersecurity_Repaired.twbx) removed those buttons in favor of native workbook tab navigation while preserving all 30 sheets, 9 dashboards, and filter actions.
