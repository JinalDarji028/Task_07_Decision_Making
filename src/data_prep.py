# src/data_prep.py
import pandas as pd, numpy as np, pathlib, logging

# Setup logging
logging.basicConfig(filename="logs/run.log", level=logging.INFO, format="%(asctime)s %(message)s")

# Fix random seed for reproducibility
np.random.seed(42)

# Paths
RAW = pathlib.Path("data/raw")
PROC = pathlib.Path("data/processed")
PROC.mkdir(parents=True, exist_ok=True)

# Load your raw CSV (replace with your filename)
df = pd.read_csv(RAW/"team_stats.csv")

# Clean: lowercase + underscores
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

# Example cleaning: drop duplicates
df = df.drop_duplicates()

# Example missingness rule: drop rows missing key metric
if "shots_on_target" in df.columns:
    df = df.dropna(subset=["shots_on_target"])

# Save cleaned file
out = PROC/"team_stats_clean.csv"
df.to_csv(out, index=False)
logging.info("Processed %d rows -> %s", len(df), out)
print("Processed rows:", len(df))
