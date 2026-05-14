"""
Script 1: Data Loading and Cleaning
====================================
Loads the retail sales dataset, inspects it, and performs
basic cleaning steps. Outputs a summary to /outputs/.
"""

import pandas as pd
import numpy as np
import os

# ── Paths ──────────────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "retail_sales_dataset.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_data(path: str) -> pd.DataFrame:
    """Load CSV and return a DataFrame."""
    df = pd.read_csv(path)
    print(f"[INFO] Loaded {df.shape[0]:,} rows × {df.shape[1]} columns from '{path}'")
    return df


def inspect_data(df: pd.DataFrame) -> None:
    """Print basic inspection info."""
    print("\n─── First 5 rows ───")
    print(df.head())

    print("\n─── Data Types ───")
    print(df.dtypes)

    print("\n─── Missing Values ───")
    missing = df.isnull().sum()
    print(missing[missing > 0] if missing.any() else "  No missing values found ✓")

    print("\n─── Duplicate Rows ───")
    dupes = df.duplicated().sum()
    print(f"  {dupes} duplicate row(s) found")


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Perform cleaning steps and return clean DataFrame."""
    # Parse dates
    df["Date"] = pd.to_datetime(df["Date"])

    # Drop duplicates if any
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)
    if before != after:
        print(f"[INFO] Removed {before - after} duplicate row(s).")

    # Strip whitespace from string columns
    str_cols = df.select_dtypes(include="object").columns
    for col in str_cols:
        df[col] = df[col].str.strip()

    # Derived columns
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Month_Name"] = df["Date"].dt.strftime("%b")
    df["Day_of_Week"] = df["Date"].dt.day_name()

    print("[INFO] Cleaning complete. New columns added: Year, Month, Month_Name, Day_of_Week")
    return df


def save_summary(df: pd.DataFrame) -> None:
    """Save a quick data summary to outputs/."""
    summary_path = os.path.join(OUTPUT_DIR, "data_summary.txt")
    with open(summary_path, "w") as f:
        f.write("=== Retail Sales Dataset — Data Summary ===\n\n")
        f.write(f"Shape: {df.shape[0]:,} rows × {df.shape[1]} columns\n")
        f.write(f"Date Range: {df['Date'].min().date()} → {df['Date'].max().date()}\n\n")
        f.write("─── Data Types ───\n")
        f.write(str(df.dtypes) + "\n\n")
        f.write("─── Missing Values ───\n")
        f.write(str(df.isnull().sum()) + "\n\n")
        f.write("─── Descriptive Statistics ───\n")
        f.write(str(df.describe()) + "\n")
    print(f"[INFO] Summary saved → {summary_path}")


if __name__ == "__main__":
    df = load_data(DATA_PATH)
    inspect_data(df)
    df = clean_data(df)
    save_summary(df)
    print("\n[DONE] Data loading & cleaning complete.")
