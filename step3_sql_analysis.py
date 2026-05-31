# ============================================================
# MGNREGA Rajasthan Analysis — Step 3: SQL Queries
# Author: Sukeshi Gupta
# This file answers your 3 core research questions using SQL
# Run AFTER step2_load_sql.py
# ============================================================

import sqlite3
import pandas as pd

pd.set_option('display.float_format', '{:.1f}'.format)
pd.set_option('display.max_columns', 20)
pd.set_option('display.width', 100)

conn = sqlite3.connect("../sql/mgnrega.db")

def run_query(title, sql, explanation=""):
    print("\n" + "═" * 60)
    print(f"  {title}")
    print("═" * 60)
    if explanation:
        print(f"  → {explanation}\n")
    result = pd.read_sql_query(sql, conn)
    print(result.to_string(index=False))
    return result


# ════════════════════════════════════════════════════════════
# QUESTION 1: Which districts have the BIGGEST gap between
#             job demanded and days provided (2020–2024)?
# ════════════════════════════════════════════════════════════

q1a = run_query(
    "Q1A: Districts ranked by AVERAGE days gap % (all years)",
    """
    SELECT
        district,
        ROUND(AVG(days_gap_pct), 1)   AS avg_days_gap_pct,
        ROUND(AVG(hh_gap_pct), 1)     AS avg_hh_gap_pct,
        ROUND(AVG(completion_rate), 1) AS avg_completion_rate,
        ROUND(AVG(st_pct), 1)          AS avg_st_pct,
        COUNT(*)                        AS years_data
    FROM mgnrega
    GROUP BY district
    ORDER BY avg_days_gap_pct DESC
    """,
    "Higher gap_pct = more unmet demand = district is failing workers"
)

q1b = run_query(
    "Q1B: Year-wise gap trend — is the gap improving or worsening?",
    """
    SELECT
        year,
        ROUND(AVG(days_gap_pct), 1)    AS avg_days_gap_pct,
        ROUND(AVG(hh_gap_pct), 1)      AS avg_hh_gap_pct,
        ROUND(AVG(completion_rate), 1) AS avg_completion_rate,
        ROUND(SUM(hh_gap), 0)          AS total_hh_unmet
    FROM mgnrega
    GROUP BY year
    ORDER BY year
    """,
    "COVID year 2020-21 vs later years — did things improve post-lockdown?"
)

q1c = run_query(
    "Q1C: Top 5 WORST districts in most recent year (2023-24)",
    """
    SELECT
        district,
        hh_demanded,
        hh_provided,
        hh_gap,
        ROUND(hh_gap_pct, 1)    AS hh_gap_pct,
        ROUND(days_gap_pct, 1)  AS days_gap_pct,
        ROUND(completion_rate, 1) AS completion_pct
    FROM mgnrega
    WHERE year = '2023-24'
    ORDER BY days_gap_pct DESC
    LIMIT 5
    """,
    "These are the districts failing workers most right now"
)

q1d = run_query(
    "Q1D: Top 5 BEST performers in 2023-24 (benchmark districts)",
    """
    SELECT
        district,
        hh_demanded,
        hh_provided,
        ROUND(hh_gap_pct, 1)      AS hh_gap_pct,
        ROUND(completion_rate, 1) AS completion_pct,
        ROUND(women_pct, 1)       AS women_pct
    FROM mgnrega
    WHERE year = '2023-24'
    ORDER BY completion_rate DESC
    LIMIT 5
    """
)


# ════════════════════════════════════════════════════════════
# QUESTION 2: Is there a pattern between women workers %
#             and completion rate?
# ════════════════════════════════════════════════════════════

q2a = run_query(
    "Q2A: Women participation quartiles vs completion rate",
    """
    SELECT
        CASE
            WHEN women_pct >= 65 THEN '4. High (65%+)'
            WHEN women_pct >= 55 THEN '3. Medium-High (55-65%)'
            WHEN women_pct >= 45 THEN '2. Medium (45-55%)'
            ELSE                      '1. Low (<45%)'
        END                             AS women_participation_band,
        COUNT(*)                        AS num_observations,
        ROUND(AVG(completion_rate), 1)  AS avg_completion_rate,
        ROUND(AVG(days_gap_pct), 1)     AS avg_days_gap_pct,
        ROUND(AVG(hh_gap_pct), 1)       AS avg_hh_gap_pct
    FROM mgnrega
    GROUP BY women_participation_band
    ORDER BY women_participation_band
    """,
    "Do districts with more women workers have better or worse completion?"
)

q2b = run_query(
    "Q2B: District-level women% vs completion (for Tableau scatter plot)",
    """
    SELECT
        district,
        year,
        ROUND(women_pct, 1)           AS women_pct,
        ROUND(completion_rate, 1)     AS completion_rate,
        ROUND(days_gap_pct, 1)        AS days_gap_pct,
        tribal_district
    FROM mgnrega
    ORDER BY district, year
    """,
    "Export this result to CSV and use in Tableau scatter plot"
)


# ════════════════════════════════════════════════════════════
# QUESTION 3: Did COVID years (2020-21) worsen the gap
#             in TRIBAL districts vs non-tribal?
# ════════════════════════════════════════════════════════════

q3a = run_query(
    "Q3A: Tribal vs Non-Tribal — gap comparison across all years",
    """
    SELECT
        year,
        CASE WHEN tribal_district = 1 THEN 'Tribal (ST>30%)' 
             ELSE 'Non-Tribal'
        END                             AS district_type,
        COUNT(DISTINCT district)        AS num_districts,
        ROUND(AVG(days_gap_pct), 1)     AS avg_days_gap_pct,
        ROUND(AVG(hh_gap_pct), 1)       AS avg_hh_gap_pct,
        ROUND(AVG(completion_rate), 1)  AS avg_completion_rate
    FROM mgnrega
    GROUP BY year, tribal_district
    ORDER BY year, tribal_district DESC
    """,
    "KEY INSIGHT: Did COVID hit tribal districts harder?"
)

q3b = run_query(
    "Q3B: Udaipur specifically — year-by-year trend",
    """
    SELECT
        year,
        hh_demanded,
        hh_provided,
        hh_gap,
        ROUND(hh_gap_pct, 1)      AS hh_gap_pct,
        ROUND(days_gap_pct, 1)    AS days_gap_pct,
        ROUND(completion_rate, 1) AS completion_rate,
        ROUND(women_pct, 1)       AS women_pct,
        ROUND(avg_wage, 0)        AS avg_wage_rs
    FROM mgnrega
    WHERE district = 'Udaipur'
    ORDER BY year
    """,
    "Your home district — use this for a personal narrative in your README"
)

q3c = run_query(
    "Q3C: Tribal belt comparison — Udaipur, Dungarpur, Banswara, Pratapgarh",
    """
    SELECT
        district,
        year,
        ROUND(st_pct, 1)           AS tribal_pop_pct,
        ROUND(days_gap_pct, 1)     AS days_gap_pct,
        ROUND(completion_rate, 1)  AS completion_rate,
        ROUND(avg_wage, 0)         AS avg_wage_rs
    FROM mgnrega
    WHERE district IN ('Udaipur', 'Dungarpur', 'Banswara', 'Pratapgarh')
    ORDER BY district, year
    """,
    "Compare the 4 tribal districts of southern Rajasthan"
)

# ════════════════════════════════════════════════════════════
# BONUS: Save key result for Tableau export
# ════════════════════════════════════════════════════════════

print("\n" + "═" * 60)
print("  EXPORTING: Full dataset for Tableau dashboard")
print("═" * 60)

full_export = pd.read_sql_query("""
    SELECT
        district,
        year,
        year_start,
        hh_demanded,
        hh_provided,
        hh_gap,
        ROUND(hh_gap_pct, 1)       AS hh_gap_pct,
        days_demanded,
        days_provided,
        days_gap,
        ROUND(days_gap_pct, 1)     AS days_gap_pct,
        ROUND(completion_rate, 1)  AS completion_rate,
        ROUND(women_pct, 1)        AS women_pct,
        ROUND(sc_pct, 1)           AS sc_pct,
        ROUND(st_pct, 1)           AS st_pct,
        ROUND(avg_wage, 0)         AS avg_wage_rs,
        expenditure_lakhs,
        tribal_district,
        works_taken,
        works_completed
    FROM mgnrega
    ORDER BY district, year
""", conn)

import os
os.makedirs("../outputs", exist_ok=True)
full_export.to_csv("../outputs/tableau_export.csv", index=False)
print(f"  ✓ Saved → ../outputs/tableau_export.csv ({len(full_export)} rows)")
print("  → Open this file in Tableau Public to build your dashboard")

conn.close()
print("\n" + "═" * 60)
print("  ✓ STEP 3 COMPLETE — Now run step4_visualise.py")
print("═" * 60)
