# ============================================================
# MGNREGA Rajasthan Analysis — Step 1: Data Cleaning
# Author: Sukeshi Gupta
# Project: District-level Demand vs Completion Gap Analysis
# ============================================================
# HOW TO RUN:
#   Open terminal → navigate to your project folder
#   Run: python step1_clean_data.py
# ============================================================

import pandas as pd
import numpy as np
import os

# ── 1. LOAD RAW DATA ─────────────────────────────────────────
print("=" * 55)
print("MGNREGA DATA CLEANING — Starting...")
print("=" * 55)

raw_path = "../data/raw/mgnrega_rajasthan_2020_2024.csv"
df = pd.read_csv(raw_path)

print(f"\n✓ Loaded data: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"  Years covered: {df['Year'].unique()}")
print(f"  Districts: {df['District'].nunique()}")

# ── 2. BASIC INSPECTION ──────────────────────────────────────
print("\n── Column names ──")
print(df.columns.tolist())

print("\n── Data types ──")
print(df.dtypes)

print("\n── Missing values check ──")
missing = df.isnull().sum()
print(missing[missing > 0] if missing.sum() > 0 else "  No missing values found ✓")

print("\n── First 3 rows ──")
print(df.head(3).to_string())

# ── 3. CLEAN & STANDARDISE ───────────────────────────────────
print("\n── Cleaning data ──")

# Strip whitespace from text columns
df['District'] = df['District'].str.strip()
df['State']    = df['State'].str.strip()
df['Year']     = df['Year'].str.strip()

# Rename columns to snake_case (easier to type in SQL)
df.columns = [col.strip().lower().replace(' ', '_') for col in df.columns]

# Rename specific columns for clarity
df = df.rename(columns={
    'households_demanded'    : 'hh_demanded',
    'households_provided'    : 'hh_provided',
    'persons_demanded'       : 'persons_demanded',
    'persons_provided'       : 'persons_provided',
    'days_demanded'          : 'days_demanded',
    'days_provided'          : 'days_provided',
    'women_workers_percent'  : 'women_pct',
    'sc_workers_percent'     : 'sc_pct',
    'st_workers_percent'     : 'st_pct',
    'total_expenditure_lakhs': 'expenditure_lakhs',
    'avg_wage_per_day'       : 'avg_wage',
    'works_taken_up'         : 'works_taken',
    'works_completed'        : 'works_completed',
    'completion_rate_percent': 'completion_rate',
})

print("  ✓ Columns renamed to snake_case")

# ── 4. DERIVE KEY ANALYSIS COLUMNS ───────────────────────────
print("\n── Creating analysis columns ──")

# 1. Gap in HOUSEHOLDS (how many households asked but didn't get work)
df['hh_gap']              = df['hh_demanded'] - df['hh_provided']
df['hh_gap_pct']          = ((df['hh_gap'] / df['hh_demanded']) * 100).round(2)

# 2. Gap in DAYS (how many days demanded vs actually given)
df['days_gap']            = df['days_demanded'] - df['days_provided']
df['days_gap_pct']        = ((df['days_gap'] / df['days_demanded']) * 100).round(2)

# 3. Days provided per household (labour intensity)
df['days_per_hh']         = (df['days_provided'] / df['hh_provided']).round(1)

# 4. Cost per day (efficiency check)
df['cost_per_day_rs']     = ((df['expenditure_lakhs'] * 100000) / df['days_provided']).round(2)

# 5. Tribal-majority district flag (ST workers > 30%)
df['tribal_district']     = df['st_pct'] > 30

# 6. Year as integer for trend analysis
df['year_start']          = df['year'].str[:4].astype(int)

print("  ✓ hh_gap, hh_gap_pct       → household demand gap")
print("  ✓ days_gap, days_gap_pct   → days demand gap")
print("  ✓ days_per_hh              → labour intensity")
print("  ✓ cost_per_day_rs          → cost efficiency")
print("  ✓ tribal_district          → True/False flag")
print("  ✓ year_start               → numeric year for trends")

# ── 5. VALIDATE DATA QUALITY ─────────────────────────────────
print("\n── Data quality checks ──")

# Logical checks
issues = []
neg_gap = df[df['hh_gap'] < 0]
if len(neg_gap) > 0:
    issues.append(f"  ⚠ {len(neg_gap)} rows where provided > demanded (check source data)")

pct_over = df[df['women_pct'] > 100]
if len(pct_over) > 0:
    issues.append(f"  ⚠ {len(pct_over)} rows with women_pct > 100")

if issues:
    for i in issues:
        print(i)
else:
    print("  ✓ All logical checks passed — data looks clean")

# ── 6. SAVE CLEANED DATA ─────────────────────────────────────
os.makedirs("../data/cleaned", exist_ok=True)
clean_path = "../data/cleaned/mgnrega_clean.csv"
df.to_csv(clean_path, index=False)
print(f"\n✓ Cleaned data saved → {clean_path}")
print(f"  Final shape: {df.shape[0]} rows × {df.shape[1]} columns")

# ── 7. QUICK SUMMARY STATS ───────────────────────────────────
print("\n── Key stats across all districts & years ──")
print(f"  Avg household gap:       {df['hh_gap_pct'].mean():.1f}%")
print(f"  Avg days gap:            {df['days_gap_pct'].mean():.1f}%")
print(f"  Avg completion rate:     {df['completion_rate'].mean():.1f}%")
print(f"  Avg wage per day:        ₹{df['avg_wage'].mean():.0f}")
print(f"  Tribal districts found:  {df[df['tribal_district']].district.nunique()}")

print("\n" + "=" * 55)
print("✓ STEP 1 COMPLETE — Now run step2_load_sql.py")
print("=" * 55)
