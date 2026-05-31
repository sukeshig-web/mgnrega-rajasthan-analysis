# ============================================================
# MGNREGA Rajasthan Analysis — Step 2: Load into SQLite
# Author: Sukeshi Gupta
# Run AFTER step1_clean_data.py
# ============================================================

import pandas as pd
import sqlite3
import os

print("=" * 55)
print("LOADING DATA INTO SQLite DATABASE...")
print("=" * 55)

# Load cleaned CSV
df = pd.read_csv("../data/cleaned/mgnrega_clean.csv")
print(f"\n✓ Loaded cleaned data: {df.shape[0]} rows")

# Create (or connect to) SQLite database
os.makedirs("../sql", exist_ok=True)
db_path = "../sql/mgnrega.db"
conn = sqlite3.connect(db_path)

# Load into table (replace if exists)
df.to_sql("mgnrega", conn, if_exists="replace", index=False)
print(f"✓ Table 'mgnrega' created in {db_path}")

# Verify
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM mgnrega")
count = cursor.fetchone()[0]
print(f"✓ Rows in database: {count}")

cursor.execute("PRAGMA table_info(mgnrega)")
cols = cursor.fetchall()
print(f"✓ Columns: {[c[1] for c in cols]}")

conn.close()
print("\n✓ STEP 2 COMPLETE — Now run step3_sql_analysis.py")
