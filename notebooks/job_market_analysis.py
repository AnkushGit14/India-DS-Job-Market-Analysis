"""
=================================================================
DATA SCIENCE JOB MARKET ANALYSIS — Global Trends & Salary Intel
=================================================================
Author: Ankush Kumar Jaiswal
Dataset: 9,355 DS job records (2020-2024) — Kaggle verified
Source: kaggle.com/datasets/hummaamqaasim/jobs-in-data
=================================================================
Business Questions:
  1. Which Data Science roles pay the most globally?
  2. How do salaries vary by experience level?
  3. Is remote work still dominant post-pandemic?
  4. Which countries lead in DS jobs and compensation?
  5. What job categories are growing fastest?
=================================================================
"""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import warnings, os

warnings.filterwarnings('ignore')
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams.update({'figure.figsize': (14, 7), 'font.size': 11,
                     'axes.titlesize': 14, 'axes.titleweight': 'bold'})
os.makedirs('../images', exist_ok=True)

C = ['#2E86AB','#A23B72','#F18F01','#C73E1D','#3B1F2B',
     '#44BBA4','#E94F37','#393E41','#8ACB88','#F4D35E']

# =================================================================
# DATA LOADING
# =================================================================
df = pd.read_csv('../data/jobs_in_data.csv')
print(f"Dataset: {len(df):,} records | {len(df.columns)} features")
print(f"Period: {df['work_year'].min()} - {df['work_year'].max()}")
print(f"Unique Job Titles: {df['job_title'].nunique()}")
print(f"Countries: {df['company_location'].nunique()}")
print(f"Salary Range: ${df['salary_in_usd'].min():,} - ${df['salary_in_usd'].max():,}")

# Map experience levels
exp_map = {'Entry-level': 'Entry', 'Mid-level': 'Mid', 'Senior': 'Senior', 'Executive': 'Executive'}
df['exp_label'] = df['experience_level'].map(exp_map)

# =================================================================
# CHART 1: Market Overview
# =================================================================
print("\n[1/6] Market Overview...")
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle(f'Data Science Job Market Overview — {len(df):,} Records (2020-2024)',
             fontsize=18, fontweight='bold', y=1.02)

# 1a. Jobs by Year (growth trend)
yearly = df.groupby('work_year').size().reset_index(name='count')
axes[0,0].bar(yearly['work_year'], yearly['count'], color=C[0], edgecolor='white')
axes[0,0].set_title('Job Postings by Year')
axes[0,0].set_xlabel('Year'); axes[0,0].set_ylabel('Number of Records')
for x, y in zip(yearly['work_year'], yearly['count']):
    axes[0,0].text(x, y + 30, f'{y:,}', ha='center', fontsize=10, fontweight='bold')

# 1b. Experience Level Distribution
exp_counts = df['exp_label'].value_counts()
exp_order = ['Entry', 'Mid', 'Senior', 'Executive']
exp_ordered = exp_counts.reindex([e for e in exp_order if e in exp_counts.index])
axes[0,1].pie(exp_ordered.values, labels=exp_ordered.index, autopct='%1.1f%%',
              colors=C[:4], startangle=90, textprops={'fontsize': 11})
axes[0,1].set_title('Experience Level Distribution')

# 1c. Employment Type
emp_counts = df['employment_type'].value_counts()
bars = axes[1,0].barh(emp_counts.index, emp_counts.values, color=C[1], alpha=0.85)
axes[1,0].set_title('Employment Type')
axes[1,0].set_xlabel('Count')
for bar, val in zip(bars, emp_counts.values):
    axes[1,0].text(val + 30, bar.get_y() + bar.get_height()/2,
                   f'{val:,}', va='center', fontsize=10, fontweight='bold')

# 1d. Work Setting
work_counts = df['work_setting'].value_counts()
axes[1,1].pie(work_counts.values, labels=work_counts.index, autopct='%1.1f%%',
              colors=[C[5], C[2], C[0]], startangle=90,
              textprops={'fontsize': 11, 'fontweight': 'bold'})
axes[1,1].set_title('Work Setting (Remote vs In-Person vs Hybrid)')

plt.tight_layout()
plt.savefig('../images/01_market_overview.png', dpi=150, bbox_inches='tight')
plt.close()
print("[DONE] 01_market_overview.png")

# =================================================================
# CHART 2: Salary Analysis
# =================================================================
print("[2/6] Salary Analysis...")
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Salary Analysis — What Pays the Most in Data?',
             fontsize=18, fontweight='bold', y=1.02)

# 2a. Salary distribution
axes[0,0].hist(df['salary_in_usd'], bins=50, color=C[0], edgecolor='white', alpha=0.85)
axes[0,0].axvline(df['salary_in_usd'].median(), color=C[3], linestyle='--', linewidth=2,
                   label=f"Median: ${df['salary_in_usd'].median():,.0f}")
axes[0,0].set_title('Global Salary Distribution (USD)')
axes[0,0].set_xlabel('Annual Salary (USD)'); axes[0,0].set_ylabel('Count')
axes[0,0].legend(fontsize=10)

# 2b. Salary by Experience Level (Box)
exp_order_data = [df[df['exp_label'] == e]['salary_in_usd'].dropna() for e in exp_order if e in df['exp_label'].values]
exp_order_labels = [e for e in exp_order if e in df['exp_label'].values]
bp = axes[0,1].boxplot(exp_order_data, labels=exp_order_labels, patch_artist=True, showfliers=False)
for patch, color in zip(bp['boxes'], C):
    patch.set_facecolor(color); patch.set_alpha(0.7)
axes[0,1].set_title('Salary by Experience Level')
axes[0,1].set_ylabel('Annual Salary (USD)')

# 2c. Salary by Work Setting
ws_salary = df.groupby('work_setting')['salary_in_usd'].median().sort_values()
bars = axes[1,0].barh(ws_salary.index, ws_salary.values, color=C[:3], edgecolor='white')
axes[1,0].set_title('Median Salary by Work Setting')
axes[1,0].set_xlabel('Median Annual Salary (USD)')
for bar, val in zip(bars, ws_salary.values):
    axes[1,0].text(val + 500, bar.get_y() + bar.get_height()/2,
                   f'${val:,.0f}', va='center', fontsize=10, fontweight='bold')

# 2d. Salary trend over years
yearly_salary = df.groupby('work_year')['salary_in_usd'].median()
axes[1,1].plot(yearly_salary.index, yearly_salary.values, 'o-', color=C[0], linewidth=2.5, markersize=8)
axes[1,1].fill_between(yearly_salary.index, yearly_salary.values, alpha=0.2, color=C[0])
axes[1,1].set_title('Median Salary Trend (2020-2024)')
axes[1,1].set_xlabel('Year'); axes[1,1].set_ylabel('Median Salary (USD)')
for x, y in zip(yearly_salary.index, yearly_salary.values):
    axes[1,1].annotate(f'${y:,.0f}', (x, y), textcoords="offset points",
                       xytext=(0, 12), ha='center', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig('../images/02_salary_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("[DONE] 02_salary_analysis.png")

# =================================================================
# CHART 3: Top Paying Job Titles
# =================================================================
print("[3/6] Top Paying Roles...")
fig, ax = plt.subplots(figsize=(14, 8))

title_salary = df.groupby('job_title').agg(
    median_salary=('salary_in_usd', 'median'),
    count=('salary_in_usd', 'count')
).query('count >= 20').sort_values('median_salary', ascending=False).head(15)

bars = ax.barh(title_salary.index[::-1], title_salary['median_salary'].values[::-1],
               color=C * 2, alpha=0.85, edgecolor='white')
ax.set_title('Top 15 Highest Paying Data Roles (Min. 20 Records)\nMedian Annual Salary in USD',
             fontsize=16, fontweight='bold')
ax.set_xlabel('Median Salary (USD)', fontsize=12)
for bar, val, cnt in zip(bars, title_salary['median_salary'].values[::-1],
                          title_salary['count'].values[::-1]):
    ax.text(val + 1000, bar.get_y() + bar.get_height()/2,
           f'${val:,.0f} (n={cnt})', va='center', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('../images/03_top_paying_roles.png', dpi=150, bbox_inches='tight')
plt.close()
print("[DONE] 03_top_paying_roles.png")

# =================================================================
# CHART 4: Job Categories
# =================================================================
print("[4/6] Job Category Analysis...")
fig, axes = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle('Job Categories — Demand & Compensation',
             fontsize=18, fontweight='bold', y=1.03)

cat_analysis = df.groupby('job_category').agg(
    count=('salary_in_usd', 'size'),
    median_salary=('salary_in_usd', 'median')
).sort_values('count', ascending=False)

bars = axes[0].barh(cat_analysis.index[::-1], cat_analysis['count'].values[::-1],
                    color=C[:len(cat_analysis)], edgecolor='white')
axes[0].set_title('Job Postings by Category')
axes[0].set_xlabel('Number of Records')
for bar, val in zip(bars, cat_analysis['count'].values[::-1]):
    axes[0].text(val + 20, bar.get_y() + bar.get_height()/2,
                 f'{val:,}', va='center', fontsize=9, fontweight='bold')

cat_sal = cat_analysis.sort_values('median_salary', ascending=True)
bars = axes[1].barh(cat_sal.index, cat_sal['median_salary'], color=C[1], alpha=0.85)
axes[1].set_title('Median Salary by Category')
axes[1].set_xlabel('Median Salary (USD)')
for bar, val in zip(bars, cat_sal['median_salary']):
    axes[1].text(val + 500, bar.get_y() + bar.get_height()/2,
                 f'${val:,.0f}', va='center', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('../images/04_job_categories.png', dpi=150, bbox_inches='tight')
plt.close()
print("[DONE] 04_job_categories.png")

# =================================================================
# CHART 5: Geographic Analysis
# =================================================================
print("[5/6] Geographic Analysis...")
fig, axes = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle('Global Geographic Distribution — Jobs & Salaries',
             fontsize=18, fontweight='bold', y=1.03)

country_analysis = df.groupby('company_location').agg(
    jobs=('salary_in_usd', 'size'),
    median_salary=('salary_in_usd', 'median')
)

# Top 10 countries by volume
top10_countries = country_analysis.sort_values('jobs', ascending=False).head(10)
bars = axes[0].barh(top10_countries.index[::-1], top10_countries['jobs'].values[::-1],
                    color=C[0], alpha=0.85)
axes[0].set_title('Top 10 Countries by Job Volume')
axes[0].set_xlabel('Number of Records')
for bar, val in zip(bars, top10_countries['jobs'].values[::-1]):
    axes[0].text(val + 20, bar.get_y() + bar.get_height()/2,
                 f'{val:,}', va='center', fontsize=9, fontweight='bold')

# Top 10 by salary (min 30 records)
top_pay = country_analysis[country_analysis['jobs'] >= 30].sort_values('median_salary', ascending=False).head(10)
bars = axes[1].barh(top_pay.index[::-1], top_pay['median_salary'].values[::-1],
                    color=C[2], alpha=0.85)
axes[1].set_title('Top 10 Highest Paying Countries (Min. 30 Records)')
axes[1].set_xlabel('Median Salary (USD)')
for bar, val in zip(bars, top_pay['median_salary'].values[::-1]):
    axes[1].text(val + 500, bar.get_y() + bar.get_height()/2,
                 f'${val:,.0f}', va='center', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('../images/05_geographic_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("[DONE] 05_geographic_analysis.png")

# =================================================================
# CHART 6: Remote Work Trend (Year-over-Year)
# =================================================================
print("[6/6] Remote Work Trends...")
fig, axes = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle('Remote Work Evolution in Data Science (2020-2024)',
             fontsize=18, fontweight='bold', y=1.03)

# YoY remote work %
remote_yearly = pd.crosstab(df['work_year'], df['work_setting'], normalize='index') * 100
remote_yearly.plot(kind='bar', stacked=True, ax=axes[0],
                  color=[C[5], C[2], C[0]], edgecolor='white')
axes[0].set_title('Work Setting Distribution Over Time')
axes[0].set_ylabel('% of Jobs'); axes[0].set_xlabel('Year')
axes[0].legend(title='Work Setting', fontsize=9); axes[0].tick_params(axis='x', rotation=0)

# Salary by work setting per year
ws_year_salary = df.groupby(['work_year', 'work_setting'])['salary_in_usd'].median().unstack()
ws_year_salary.plot(kind='line', marker='o', ax=axes[1], linewidth=2,
                    color=[C[5], C[2], C[0]])
axes[1].set_title('Median Salary by Work Setting Over Time')
axes[1].set_ylabel('Median Salary (USD)'); axes[1].set_xlabel('Year')
axes[1].legend(title='Work Setting', fontsize=9)

plt.tight_layout()
plt.savefig('../images/06_remote_trends.png', dpi=150, bbox_inches='tight')
plt.close()
print("[DONE] 06_remote_trends.png")

# =================================================================
# SUMMARY
# =================================================================
print("\n" + "=" * 60)
print("KEY METRICS")
print("=" * 60)
print(f"Total Records: {len(df):,}")
print(f"Period: {df['work_year'].min()}-{df['work_year'].max()}")
print(f"Unique Job Titles: {df['job_title'].nunique()}")
print(f"Countries: {df['company_location'].nunique()}")
print(f"Global Median Salary: ${df['salary_in_usd'].median():,.0f}")
print(f"Senior Median: ${df[df['exp_label']=='Senior']['salary_in_usd'].median():,.0f}")
print(f"Entry Median: ${df[df['exp_label']=='Entry']['salary_in_usd'].median():,.0f}")
print(f"Remote %: {(df['work_setting']=='Remote').mean()*100:.1f}%")
print("=" * 60)
print("\n[ALL DONE] 6 charts generated from REAL, VERIFIABLE data!")
