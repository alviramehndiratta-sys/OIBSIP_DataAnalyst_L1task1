"""
Script 2: Descriptive Statistics
==================================
Calculates mean, median, mode, std, and other descriptive
statistics for the retail sales dataset.
"""

import pandas as pd
import numpy as np
from scipy import stats
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "retail_sales_dataset.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_clean(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"])
    return df


def descriptive_stats(df: pd.DataFrame) -> dict:
    """Compute descriptive statistics for numeric columns."""
    numeric_cols = ["Age", "Quantity", "Price per Unit", "Total Amount"]
    results = {}

    print("\n=== Descriptive Statistics ===\n")
    for col in numeric_cols:
        series = df[col]
        mode_val = series.mode()[0]
        stat = {
            "mean":     round(series.mean(), 2),
            "median":   round(series.median(), 2),
            "mode":     mode_val,
            "std":      round(series.std(), 2),
            "variance": round(series.var(), 2),
            "min":      series.min(),
            "max":      series.max(),
            "range":    series.max() - series.min(),
            "skewness": round(series.skew(), 4),
            "kurtosis": round(series.kurt(), 4),
            "Q1":       series.quantile(0.25),
            "Q3":       series.quantile(0.75),
            "IQR":      round(series.quantile(0.75) - series.quantile(0.25), 2),
        }
        results[col] = stat

        print(f"── {col} ──")
        for k, v in stat.items():
            print(f"   {k:<12}: {v}")
        print()

    return results


def category_stats(df: pd.DataFrame) -> None:
    """Stats broken down by product category."""
    print("=== Sales by Product Category ===\n")
    cat_summary = df.groupby("Product Category").agg(
        Transactions=("Transaction ID", "count"),
        Total_Revenue=("Total Amount", "sum"),
        Avg_Transaction=("Total Amount", "mean"),
        Avg_Quantity=("Quantity", "mean"),
        Avg_Price=("Price per Unit", "mean"),
    ).round(2)
    print(cat_summary)
    print()


def gender_stats(df: pd.DataFrame) -> None:
    """Stats broken down by gender."""
    print("=== Sales by Gender ===\n")
    gender_summary = df.groupby("Gender").agg(
        Transactions=("Transaction ID", "count"),
        Total_Revenue=("Total Amount", "sum"),
        Avg_Transaction=("Total Amount", "mean"),
        Avg_Age=("Age", "mean"),
    ).round(2)
    print(gender_summary)
    print()


def age_group_stats(df: pd.DataFrame) -> None:
    """Stats broken down by age group."""
    bins = [18, 25, 35, 45, 55, 65]
    labels = ["18-24", "25-34", "35-44", "45-54", "55-64"]
    df["Age Group"] = pd.cut(df["Age"], bins=bins, labels=labels, right=False)
    print("=== Sales by Age Group ===\n")
    age_summary = df.groupby("Age Group", observed=True).agg(
        Transactions=("Transaction ID", "count"),
        Total_Revenue=("Total Amount", "sum"),
        Avg_Transaction=("Total Amount", "mean"),
    ).round(2)
    print(age_summary)
    print()


def save_stats(results: dict) -> None:
    out_path = os.path.join(OUTPUT_DIR, "descriptive_statistics.txt")
    with open(out_path, "w") as f:
        f.write("=== Retail Sales — Descriptive Statistics ===\n\n")
        for col, stat in results.items():
            f.write(f"── {col} ──\n")
            for k, v in stat.items():
                f.write(f"   {k:<12}: {v}\n")
            f.write("\n")
    print(f"[INFO] Statistics saved → {out_path}")


if __name__ == "__main__":
    df = load_clean(DATA_PATH)
    results = descriptive_stats(df)
    category_stats(df)
    gender_stats(df)
    age_group_stats(df)
    save_stats(results)
    print("\n[DONE] Descriptive statistics complete.")
