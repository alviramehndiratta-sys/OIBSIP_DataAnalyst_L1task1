"""
Script 5: Visualizations & Final Report
=========================================
Generates summary visualizations (heatmaps, correlation matrix,
spend distribution) and writes a final recommendations report.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH  = os.path.join(BASE_DIR, "data", "retail_sales_dataset.csv")
VIZ_DIR    = os.path.join(BASE_DIR, "visualizations")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(VIZ_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

sns.set_theme(style="whitegrid")


def load_clean(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Date"]       = pd.to_datetime(df["Date"])
    df["Month"]      = df["Date"].dt.month
    df["Month_Name"] = df["Date"].dt.strftime("%b")
    df["Day_of_Week"]= df["Date"].dt.day_name()
    bins   = [18, 25, 35, 45, 55, 65]
    labels = ["18-24", "25-34", "35-44", "45-54", "55-64"]
    df["Age Group"] = pd.cut(df["Age"], bins=bins, labels=labels, right=False)
    return df


def correlation_heatmap(df: pd.DataFrame) -> None:
    numeric = df[["Age", "Quantity", "Price per Unit", "Total Amount"]]
    corr = numeric.corr()
    print("=== Correlation Matrix ===")
    print(corr.round(3), "\n")

    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(corr, annot=True, fmt=".3f", cmap="coolwarm",
                center=0, linewidths=0.5, ax=ax,
                annot_kws={"size": 12})
    ax.set_title("Correlation Heatmap — Numeric Variables",
                 fontsize=14, fontweight="bold")
    plt.tight_layout()
    path = os.path.join(VIZ_DIR, "correlation_heatmap.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[INFO] Saved → {path}")


def monthly_category_heatmap(df: pd.DataFrame) -> None:
    MONTH_ORDER = ["Jan","Feb","Mar","Apr","May","Jun",
                   "Jul","Aug","Sep","Oct","Nov","Dec"]
    pivot = df.pivot_table(
        index="Month_Name", columns="Product Category",
        values="Total Amount", aggfunc="sum"
    ).reindex(MONTH_ORDER).dropna(how="all")

    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlOrRd",
                linewidths=0.5, ax=ax)
    ax.set_title("Monthly Revenue Heatmap by Product Category",
                 fontsize=14, fontweight="bold")
    ax.set_xlabel("Product Category")
    ax.set_ylabel("Month")
    plt.tight_layout()
    path = os.path.join(VIZ_DIR, "monthly_category_heatmap.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[INFO] Saved → {path}")


def spend_distribution(df: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    fig.suptitle("Total Amount Distribution by Category",
                 fontsize=14, fontweight="bold")
    categories = df["Product Category"].unique()
    colors = {"Beauty": "#4C72B0", "Clothing": "#DD8452", "Electronics": "#55A868"}

    for ax, cat in zip(axes, categories):
        data = df[df["Product Category"] == cat]["Total Amount"]
        ax.hist(data, bins=20, color=colors.get(cat, "steelblue"), edgecolor="white")
        ax.axvline(data.mean(), color="red", linestyle="--", label=f"Mean: ${data.mean():,.0f}")
        ax.axvline(data.median(), color="orange", linestyle="--", label=f"Median: ${data.median():,.0f}")
        ax.set_title(cat)
        ax.set_xlabel("Total Amount ($)")
        ax.set_ylabel("Frequency")
        ax.legend(fontsize=8)

    plt.tight_layout()
    path = os.path.join(VIZ_DIR, "spend_distribution.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[INFO] Saved → {path}")


def age_spend_scatter(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(10, 6))
    categories = df["Product Category"].unique()
    colors = {"Beauty": "#4C72B0", "Clothing": "#DD8452", "Electronics": "#55A868"}

    for cat in categories:
        subset = df[df["Product Category"] == cat]
        ax.scatter(subset["Age"], subset["Total Amount"],
                   alpha=0.5, label=cat, color=colors.get(cat), s=40)

    ax.set_title("Age vs Total Spend by Product Category",
                 fontsize=14, fontweight="bold")
    ax.set_xlabel("Age")
    ax.set_ylabel("Total Amount ($)")
    ax.legend(title="Category")
    plt.tight_layout()
    path = os.path.join(VIZ_DIR, "age_vs_spend.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[INFO] Saved → {path}")


def save_recommendations(df: pd.DataFrame) -> None:
    total_rev  = df["Total Amount"].sum()
    top_cat    = df.groupby("Product Category")["Total Amount"].sum().idxmax()
    top_gender = df.groupby("Gender")["Total Amount"].sum().idxmax()
    top_age    = (df.groupby("Age Group", observed=True)["Total Amount"]
                    .sum().idxmax())
    best_month = (df.groupby("Month_Name")["Total Amount"]
                    .sum().idxmax())

    report = f"""
=== Retail Sales EDA — Final Report & Recommendations ===

DATASET SUMMARY
---------------
Total Transactions : {len(df):,}
Total Revenue      : ${total_rev:,.2f}
Average Transaction: ${df['Total Amount'].mean():,.2f}
Date Range         : {df['Date'].min().date()} → {df['Date'].max().date()}

KEY FINDINGS
------------
1. Top Revenue Category : {top_cat}
2. Higher Spending Gender: {top_gender}
3. Highest Spending Age  : {top_age}
4. Best Revenue Month    : {best_month}

RECOMMENDATIONS
---------------
1. FOCUS ON {top_cat.upper()}
   → Highest revenue generator. Expand product range and run targeted
     promotions to capture more wallet share in this category.

2. TARGET {top_age} AGE GROUP
   → This cohort drives the most revenue. Personalize marketing campaigns
     and loyalty programs for this segment.

3. SEASONAL CAMPAIGNS
   → {best_month} shows peak performance. Plan inventory and ad spend
     around this period for maximum ROI.

4. CROSS-SELL OPPORTUNITIES
   → Bundle Beauty + Clothing products for female customers; bundle
     Electronics with other categories for male customers.

5. CUSTOMER RETENTION
   → Identify top 10% customers by revenue and introduce a VIP rewards
     programme to reduce churn and increase lifetime value.

6. WEAKER MONTHS
   → Identify low-revenue months and introduce flash sales or discount
     events to smooth revenue throughout the year.
"""
    print(report)
    path = os.path.join(OUTPUT_DIR, "final_report.txt")
    with open(path, "w") as f:
        f.write(report)
    print(f"[INFO] Report saved → {path}")


if __name__ == "__main__":
    df = load_clean(DATA_PATH)
    correlation_heatmap(df)
    monthly_category_heatmap(df)
    spend_distribution(df)
    age_spend_scatter(df)
    save_recommendations(df)
    print("\n[DONE] Visualizations & final report complete.")
