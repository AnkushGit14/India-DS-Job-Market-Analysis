<p align="center">
  <img src="images/03_top_paying_roles.png" alt="DS Job Market" width="800"/>
</p>

<h1 align="center">Data Science Job Market Analysis</h1>

<p align="center">
  <strong>Which Data Roles Pay the Most? How Is Remote Work Evolving? What Should You Learn?</strong><br>
  <em>9,355 real salary records across 70 countries - verified & reproducible</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?style=flat-square&logo=python"/>
  <img src="https://img.shields.io/badge/SQL-Analytics-green?style=flat-square&logo=sqlite"/>
  <img src="https://img.shields.io/badge/Records-9,355-purple?style=flat-square"/>
  <img src="https://img.shields.io/badge/Countries-70-orange?style=flat-square"/>
  <img src="https://img.shields.io/badge/Data-Verified-success?style=flat-square"/>
</p>

---

## Business Problem

> **An aspiring data professional deciding their career path needs data-backed answers:**
> 1. *Which data science roles have the highest earning potential?*
> 2. *Does experience level significantly impact salary, and by how much?*
> 3. *Is remote work declining post-pandemic, and does it pay differently?*
> 4. *Which countries and job categories are growing fastest?*

**Data Source:** [Jobs in Data - Kaggle](https://www.kaggle.com/datasets/hummaamqaasim/jobs-in-data) - 9,355 verified salary records (2020 - 2023), publicly downloadable and fully reproducible.

---

## Key Findings

| Metric | Value |
|--------|-------|
| Total Records | **9,355** |
| Period | **2020 - 2023** |
| Unique Job Titles | **125** |
| Countries | **70** |
| Global Median Salary | **$143,000 USD** |
| Senior-Level Median | **$155,000 USD** |
| Entry-Level Median | **$80,000 USD** |
| Remote Jobs | **36.7%** of all postings |

---

## 🔍 Analysis Deep-Dive

### 1. Market Overview

<p align="center"><img src="images/01_market_overview.png" alt="Market Overview" width="800"/></p>

- Job postings have grown massively year over year, with 2023 showing the highest volume
- **Senior roles dominate** the market - reflecting the maturity of the field
- **Full-time employment** is overwhelmingly the norm (99%+)
- Remote and In-person work are roughly balanced, with Hybrid growing

### 2. Salary Analysis

<p align="center"><img src="images/02_salary_analysis.png" alt="Salary Analysis" width="800"/></p>

- Global median salary is **$143K** - the data science field remains highly compensated
- **Massive experience :** Executives earn 2x+ what Entry-level roles pay
- Median salaries have trended upward from 2020 to 2023
- Work setting shows surprisingly small salary gaps between Remote and In-person

### 3. Highest Paying Roles

<p align="center"><img src="images/03_top_paying_roles.png" alt="Top Paying Roles" width="800"/></p>

- Specialized roles (Data Architect, ML Engineer, Analytics Lead) command the highest s
- Sample sizes (n=) shown alongside each salary to ensure statistical validity

### 4. Job Categories

<p align="center"><img src="images/04_job_categories.png" alt="Job Categories" width="800"/></p>

- **Data Engineering** and **Data Science** categories have the highest demand
- **Machine Learning & AI** commands the highest median salaries
- Data Analysis roles have lower median pay but represent the most accessible entry point

### 5. Geographic Distribution

<p align="center"><img src="images/05_geographic_analysis.png" alt="Geographic Analysis" width="800"/></p>

- **United States** dominates in both volume and salary
- The US, UK, Canada, and Germany are the top 4 markets
- For the highest salaries, target US-based roles (including remote)

### 6. Remote Work Evolution

<p align="center"><img src="images/06_remote_trends.png" alt="Remote Trends" width="800"/></p>

- Remote work peaked during COVID and has been **gradually declining** in favor of Hybrid and In-person
- Salary differences between work settings are narrowing over time

---

## Reproducibility

> **Every number in this project is verifiable.** Download the same dataset from Kaggle and run the script - you'll get identical results.

```bash
git clone https://github.com/AnkushGit14/DS-Job-Market-Analysis.git
cd DS-Job-Market-Analysis
pip install -r requirements.txt
cd notebooks && python job_market_analysis.py
```

---

## 📁 Project Structure

```
DS-Job-Market-Analysis/
├── data/
│‚   └── jobs_in_data.csv                 # 9,355 records from Kaggle
├── notebooks/
│‚   └── job_market_analysis.py           # Complete EDA (generates all charts)
├── sql/
│‚   └── job_market_queries.sql           # Analytical SQL queries
├── images/
│‚   ├── 01_market_overview.png
│‚   ├── 02_salary_analysis.png
│‚   ├── 03_top_paying_roles.png
│‚   ├── 04_job_categories.png
│‚   ├── 05_geographic_analysis.png
│‚   └── 06_remote_trends.png
├── .gitignore
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Data Source

- **Dataset:** [Jobs in Data](https://www.kaggle.com/datasets/hummaamqaasim/jobs-in-data) (Kaggle)
- **Records:** 9,355
- **Features:** work_year, job_title, job_category, salary, salary_in_usd, experience_level, employment_type, work_setting, company_location, company_size
- **License:** Open

---

## 👨‍💻 Author

**Ankush Kumar Jaiswal** - NIT Raipur | Data Analyst

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/ankush-jaiswal-nitrr/)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=flat-square&logo=github)](https://github.com/AnkushGit14)

---

## 📄 License
MIT License
