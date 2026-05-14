"""
Script 3: Time Series Analysis
================================
Analyzes sales trends over time — monthly, weekly, and daily patterns.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "retail_sales_dataset.csv")
VIZ_DIR   = os.path.join(BASE_DIR, "visualizations")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(VIZ_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

MONTH_ORDER = ["Jan","Feb","Mar","Apr","May","Jun",
               "Jul","Aug","Sep","Oct","Nov","Dec"]
DAY_ORDER   = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]


def load_clean(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Date"]       = pd.to_datetime(df["Date"])
    df["Year"]       = df["Date"].dt.year
    df["Month"]      = df["Date"].dt.month
    df["Month_Name"] = df["Date"].dt.strftime("%b")
    df["Day_of_Week"]= df["Date"].dt.day_name()
    return df


def monthly_trends(df: pd.DataFrame) -> pd.DataFrame:
    monthly = (
        df.groupby(["Year", "Month", "Month_Name"])
          .agg(Total_Revenue=("Total Amount","sum"),
               Transactions=("Transaction ID","count"),
               Avg_Transaction=("Total Amount","mean"))
          .reset_index()
          .sort_values(["Year","Month"])
    )
    print("=== Monthly Sales Trends ===")
    print(monthly.to_string(index=False))
    return monthly


def plot_monthly_revenue(monthly: pd.DataFrame) -> None:
    fig, axes = plt.subplots(2, 1, figsize=(12, 10))
    fig.suptitle("Monthly Sales Trends", fontsize=16, fontweight="bold")

    # Revenue
    for year, grp in monthly.groupby("Year"):
        axes[0].plot(grp["Month_Name"], grp["Total_Revenue"],
                     marker="o", label=str(year), linewidth=2)
    axes[0].set_title("Total Revenue by Month")
    axes[0].set_xlabel("Month")
    axes[0].set_ylabel("Revenue ($)")
    axes[0].legend()
    axes[0].tick_params(axis="x", rotation=45)
    axes[0].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))

    # Transactions
    for year, grp in monthly.groupby("Year"):
        axes[1].bar(grp["Month_Name"], grp["Transactions"],
                    label=str(year), alpha=0.7)
    axes[1].set_title("Number of Transactions by Month")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Transactions")
    axes[1].legend()
    axes[1].tick_params(axis="x", rotation=45)

    plt.tight_layout()
    path = os.path.join(VIZ_DIR, "monthly_trends.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[INFO] Saved → {path}")


def day_of_week_trends(df: pd.DataFrame) -> None:
    dow = (
        df.groupby("Day_of_Week")
          .agg(Total_Revenue=("Total Amount","sum"),
               Transactions=("Transaction ID","count"))
          .reindex(DAY_ORDER)
    )
    print("\n=== Sales by Day of Week ===")
    print(dow)

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(dow.index, dow["Total_Revenue"],
                  color=plt.cm.Blues(np.linspace(0.4, 0.9, 7)))
    ax.set_title("Total Revenue by Day of Week", fontsize=14, fontweight="bold")
    ax.set_xlabel("Day of Week")
    ax.set_ylabel("Revenue ($)")
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.tick_params(axis="x", rotation=30)
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width()/2,
                bar.get_height() + 500,
                f"${bar.get_height():,.0f}",
                ha="center", va="bottom", fontsize=8)
    plt.tight_layout()
    path = os.path.join(VIZ_DIR, "day_of_week_revenue.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[INFO] Saved → {path}")


def rolling_average(df: pd.DataFrame) -> None:
    daily = df.groupby("Date")["Total Amount"].sum().reset_index()
    daily = daily.sort_values("Date")
    daily["7d_MA"]  = daily["Total Amount"].rolling(7).mean()
    daily["30d_MA"] = daily["Total Amount"].rolling(30).mean()

    fig, ax = plt.subplots(figsize=(14, 6))
    ax.plot(daily["Date"], daily["Total Amount"],
            alpha=0.3, color="steelblue", label="Daily Revenue")
    ax.plot(daily["Date"], daily["7d_MA"],
            color="orange", linewidth=2, label="7-Day Moving Avg")
    ax.plot(daily["Date"], daily["30d_MA"],
            color="red", linewidth=2, label="30-Day Moving Avg")
    ax.set_title("Daily Revenue with Moving Averages", fontsize=14, fontweight="bold")
    ax.set_xlabel("Date")
    ax.set_ylabel("Revenue ($)")
    ax.legend()
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    plt.xticks(rotation=45)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    plt.tight_layout()
    path = os.path.join(VIZ_DIR, "rolling_average.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[INFO] Saved → {path}")


if __name__ == "__main__":
    df = load_clean(DATA_PATH)
    monthly = monthly_trends(df)
    plot_monthly_revenue(monthly)
    day_of_week_trends(df)
    rolling_average(df)
    print("\n[DONE] Time series analysis complete.")
