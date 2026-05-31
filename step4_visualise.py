# ============================================================
# MGNREGA Rajasthan Analysis — Step 4: Visualisations
# Author: Sukeshi Gupta
# Creates charts to publish on GitHub and Tableau Public
# Run AFTER step3_sql_analysis.py
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import sqlite3
import os

os.makedirs("../outputs", exist_ok=True)
conn = sqlite3.connect("../sql/mgnrega.db")
df   = pd.read_sql_query("SELECT * FROM mgnrega", conn)
conn.close()

plt.rcParams.update({
    'font.family'  : 'DejaVu Sans',
    'axes.spines.top'   : False,
    'axes.spines.right' : False,
    'axes.grid'    : True,
    'grid.alpha'   : 0.3,
    'figure.dpi'   : 130,
})

COLORS = {
    'primary'  : '#1B4F72',
    'accent'   : '#E74C3C',
    'tribal'   : '#884EA0',
    'neutral'  : '#85929E',
    'positive' : '#1E8449',
    'warning'  : '#D4AC0D',
}

# ── CHART 1: District Gap Ranking (Horizontal Bar) ───────────
print("Creating Chart 1: District gap ranking...")

district_avg = (df.groupby('district')
                  .agg(avg_days_gap_pct=('days_gap_pct','mean'),
                       avg_st_pct=('st_pct','mean'))
                  .reset_index()
                  .sort_values('avg_days_gap_pct', ascending=True))

fig, ax = plt.subplots(figsize=(10, 7))
colors  = [COLORS['tribal'] if st > 30 else COLORS['primary']
           for st in district_avg['avg_st_pct']]

bars = ax.barh(district_avg['district'],
               district_avg['avg_days_gap_pct'],
               color=colors, height=0.6)

for bar, val in zip(bars, district_avg['avg_days_gap_pct']):
    ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
            f'{val:.1f}%', va='center', fontsize=9, color='#2C3E50')

ax.set_xlabel("Average Days Demand Gap % (2020–24)", fontsize=11)
ax.set_title("MGNREGA Rajasthan: Which Districts Leave Workers Unserved?\n"
             "Average gap between days demanded vs provided (2020–24)",
             fontsize=12, fontweight='bold', pad=15)

tribal_patch  = mpatches.Patch(color=COLORS['tribal'],  label='Tribal district (ST > 30%)')
regular_patch = mpatches.Patch(color=COLORS['primary'], label='Non-tribal district')
ax.legend(handles=[tribal_patch, regular_patch], loc='lower right', fontsize=9)

ax.axvline(district_avg['avg_days_gap_pct'].mean(), color=COLORS['accent'],
           linestyle='--', linewidth=1.2, label='State average')
ax.text(district_avg['avg_days_gap_pct'].mean() + 0.2, 0.5,
        f"State avg: {district_avg['avg_days_gap_pct'].mean():.1f}%",
        color=COLORS['accent'], fontsize=9, transform=ax.get_xaxis_transform())

plt.tight_layout()
plt.savefig("../outputs/chart1_district_gap_ranking.png", bbox_inches='tight')
plt.close()
print("  ✓ Saved chart1_district_gap_ranking.png")


# ── CHART 2: Year-wise trend (line chart) ────────────────────
print("Creating Chart 2: Year-wise gap trend...")

yearly = df.groupby('year').agg(
    avg_gap=('days_gap_pct','mean'),
    avg_comp=('completion_rate','mean')
).reset_index()

fig, ax1 = plt.subplots(figsize=(10, 5))
ax2 = ax1.twinx()

x = range(len(yearly))
ax1.plot(x, yearly['avg_gap'],  color=COLORS['accent'],   marker='o', linewidth=2.2,
         markersize=8, label='Avg days gap %')
ax2.plot(x, yearly['avg_comp'], color=COLORS['positive'], marker='s', linewidth=2.2,
         linestyle='--', markersize=8, label='Avg completion rate %')

for i, (gap, comp) in enumerate(zip(yearly['avg_gap'], yearly['avg_comp'])):
    ax1.annotate(f'{gap:.1f}%',  (i, gap),  textcoords="offset points",
                 xytext=(0, 10), ha='center', fontsize=10, color=COLORS['accent'])
    ax2.annotate(f'{comp:.1f}%', (i, comp), textcoords="offset points",
                 xytext=(0,-18), ha='center', fontsize=10, color=COLORS['positive'])

ax1.set_xticks(x)
ax1.set_xticklabels(yearly['year'], fontsize=11)
ax1.set_ylabel("Days Demand Gap %", color=COLORS['accent'], fontsize=11)
ax2.set_ylabel("Works Completion Rate %", color=COLORS['positive'], fontsize=11)
ax1.set_title("MGNREGA Rajasthan: 4-Year Trend in Demand Gap & Completion Rate",
              fontsize=12, fontweight='bold', pad=15)

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left', fontsize=9)

plt.tight_layout()
plt.savefig("../outputs/chart2_yearly_trend.png", bbox_inches='tight')
plt.close()
print("  ✓ Saved chart2_yearly_trend.png")


# ── CHART 3: Tribal vs Non-Tribal COVID comparison ───────────
print("Creating Chart 3: Tribal vs Non-Tribal COVID impact...")

tribal_yr = df.groupby(['year','tribal_district']).agg(
    avg_gap=('days_gap_pct','mean')
).reset_index()

tribal_yes = tribal_yr[tribal_yr['tribal_district']==True]
tribal_no  = tribal_yr[tribal_yr['tribal_district']==False]

x     = np.arange(len(yearly['year']))
width = 0.35
fig, ax = plt.subplots(figsize=(10, 5))

b1 = ax.bar(x - width/2, tribal_yes['avg_gap'].values, width,
            label='Tribal districts (ST>30%)', color=COLORS['tribal'], alpha=0.85)
b2 = ax.bar(x + width/2, tribal_no['avg_gap'].values, width,
            label='Non-tribal districts', color=COLORS['primary'], alpha=0.85)

for bar in b1:
    ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.3,
            f'{bar.get_height():.1f}%', ha='center', va='bottom', fontsize=9)
for bar in b2:
    ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.3,
            f'{bar.get_height():.1f}%', ha='center', va='bottom', fontsize=9)

ax.set_xticks(x)
ax.set_xticklabels(yearly['year'], fontsize=11)
ax.set_ylabel("Average Days Demand Gap %", fontsize=11)
ax.set_title("MGNREGA: Did COVID Widen the Gap in Tribal Districts?\n"
             "Rajasthan — Tribal vs Non-Tribal district comparison",
             fontsize=12, fontweight='bold', pad=15)

ax.axvspan(-0.5, 0.5, alpha=0.08, color=COLORS['accent'])
ax.text(0, ax.get_ylim()[1]*0.95, 'COVID\nyear', ha='center',
        fontsize=9, color=COLORS['accent'])

ax.legend(fontsize=10)
plt.tight_layout()
plt.savefig("../outputs/chart3_tribal_covid_comparison.png", bbox_inches='tight')
plt.close()
print("  ✓ Saved chart3_tribal_covid_comparison.png")


# ── CHART 4: Women participation vs Completion scatter ───────
print("Creating Chart 4: Women % vs Completion Rate scatter...")

fig, ax = plt.subplots(figsize=(9, 6))

tribal_df     = df[df['tribal_district'] == True]
non_tribal_df = df[df['tribal_district'] == False]

ax.scatter(non_tribal_df['women_pct'], non_tribal_df['completion_rate'],
           color=COLORS['primary'], alpha=0.55, s=60, label='Non-tribal')
ax.scatter(tribal_df['women_pct'], tribal_df['completion_rate'],
           color=COLORS['tribal'], alpha=0.75, s=80, marker='^', label='Tribal (ST>30%)')

z = np.polyfit(df['women_pct'], df['completion_rate'], 1)
p = np.poly1d(z)
x_line = np.linspace(df['women_pct'].min(), df['women_pct'].max(), 100)
ax.plot(x_line, p(x_line), color=COLORS['accent'], linewidth=1.8,
        linestyle='--', label='Trend line')

corr = df['women_pct'].corr(df['completion_rate'])
ax.text(0.05, 0.92, f'Correlation: {corr:.2f}', transform=ax.transAxes,
        fontsize=11, color=COLORS['accent'],
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))

ax.set_xlabel("Women Workers %", fontsize=11)
ax.set_ylabel("Works Completion Rate %", fontsize=11)
ax.set_title("MGNREGA Rajasthan: Do Districts with More Women Workers\n"
             "Have Higher Work Completion Rates?",
             fontsize=12, fontweight='bold', pad=15)
ax.legend(fontsize=9)
plt.tight_layout()
plt.savefig("../outputs/chart4_women_completion_scatter.png", bbox_inches='tight')
plt.close()
print("  ✓ Saved chart4_women_completion_scatter.png")

print("\n" + "=" * 55)
print("✓ ALL CHARTS SAVED to ../outputs/")
print("  → Add these PNG files to your GitHub repo")
print("  → Reference them in your README.md")
print("  → Upload tableau_export.csv to Tableau Public")
print("=" * 55)
