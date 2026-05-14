"""
Script 4: Customer and Product Analysis
=========================================
Analyzes customer demographics and purchasing behavior,
and breaks down performance by product category.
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

sns.set_theme(style="whitegrid", palette="muted")


def load_clean(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"])
    bins   = [18, 25, 35, 45, 55, 65]
    labels = ["18-24", "25-34", "35-44", "45-54", "55-64"]
    df["Age Group"] = pd.cut(df["Age"], bins=bins, labels=labels, right=False)
    return df


# ── Customer Analysis ──────────────────────────────────────────────────────────

def gender_analysis(df: pd.DataFrame) -> None:
    gender = df.groupby("Gender").agg(
        Transactions=("Transaction ID","count"),
        Total_Revenue=("Total Amount","sum"),
        Avg_Spend=("Total Amount","mean"),
    ).round(2)
    print("=== Gender Analysis ===")
    print(gender, "\n")

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle("Sales Analysis by Gender", fontsize=14, fontweight="bold")
    metrics = ["Transactions", "Total_Revenue", "Avg_Spend"]
    titles  = ["Transactions", "Total Revenue ($)", "Avg Spend per Transaction ($)"]
    colors  = ["#4C72B0", "#DD8452"]

    for ax, metric, title in zip(axes, metrics, titles):
        ax.bar(gender.index, gender[metric], color=colors)
        ax.set_title(title)
        ax.set_ylabel(title)
        for i, v in enumerate(gender[metric]):
            ax.text(i, v * 1.01, f"{v:,.0f}", ha="center", fontsize=9)

    plt.tight_layout()
    path = os.path.join(VIZ_DIR, "gender_analysis.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[INFO] Saved → {path}")


def age_analysis(df: pd.DataFrame) -> None:
    age_grp = df.groupby("Age Group", observed=True).agg(
        Transactions=("Transaction ID","count"),
        Total_Revenue=("Total Amount","sum"),
        Avg_Spend=("Total Amount","mean"),
    ).round(2)
    print("=== Age Group Analysis ===")
    print(age_grp, "\n")

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(age_grp.index.astype(str), age_grp["Total_Revenue"],
                  color=sns.color_palette("Blues_d", len(age_grp)))
    ax.set_title("Total Revenue by Age Group", fontsize=14, fontweight="bold")
    ax.set_xlabel("Age Group")
    ax.set_ylabel("Revenue ($)")
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width()/2,
                bar.get_height() + 200,
                f"${bar.get_height():,.0f}",
                ha="center", fontsize=9)
    plt.tight_layout()
    path = os.path.join(VIZ_DIR, "age_group_revenue.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[INFO] Saved → {path}")


def age_distribution(df: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle("Age Distribution of Customers", fontsize=14, fontweight="bold")

    axes[0].hist(df["Age"], bins=20, color="steelblue", edgecolor="white")
    axes[0].set_title("Overall Age Distribution")
    axes[0].set_xlabel("Age")
    axes[0].set_ylabel("Frequency")

    for gender, grp in df.groupby("Gender"):
        axes[1].hist(grp["Age"], bins=20, alpha=0.6, label=gender, edgecolor="white")
    axes[1].set_title("Age Distribution by Gender")
    axes[1].set_xlabel("Age")
    axes[1].set_ylabel("Frequency")
    axes[1].legend()

    plt.tight_layout()
    path = os.path.join(VIZ_DIR, "age_distribution.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[INFO] Saved → {path}")


# ── Product Analysis ───────────────────────────────────────────────────────────

def product_category_analysis(df: pd.DataFrame) -> None:
    cat = df.groupby("Product Category").agg(
        Transactions=("Transaction ID","count"),
        Total_Revenue=("Total Amount","sum"),
        Avg_Spend=("Total Amount","mean"),
        Avg_Quantity=("Quantity","mean"),
        Total_Units=("Quantity","sum"),
    ).round(2)
    print("=== Product Category Analysis ===")
    print(cat, "\n")

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Product Category Analysis", fontsize=16, fontweight="bold")
    colors = ["#4C72B0", "#DD8452", "#55A868"]

    # Revenue pie
    axes[0,0].pie(cat["Total_Revenue"], labels=cat.index,
                  autopct="%1.1f%%", colors=colors, startangle=140)
    axes[0,0].set_title("Revenue Share by Category")

    # Transactions bar
    axes[0,1].bar(cat.index, cat["Transactions"], color=colors)
    axes[0,1].set_title("Transactions by Category")
    axes[0,1].set_ylabel("Count")

    # Avg spend bar
    axes[1,0].bar(cat.index, cat["Avg_Spend"], color=colors)
    axes[1,0].set_title("Avg Spend per Transaction")
    axes[1,0].set_ylabel("$")
    for i, v in enumerate(cat["Avg_Spend"]):
        axes[1,0].text(i, v + 5, f"${v:.0f}", ha="center", fontsize=9)

    # Total units bar
    axes[1,1].bar(cat.index, cat["Total_Units"], color=colors)
    axes[1,1].set_title("Total Units Sold by Category")
    axes[1,1].set_ylabel("Units")

    plt.tight_layout()
    path = os.path.join(VIZ_DIR, "product_category_analysis.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[INFO] Saved → {path}")


def gender_category_crosstab(df: pd.DataFrame) -> None:
    cross = pd.crosstab(df["Gender"], df["Product Category"],
                        values=df["Total Amount"], aggfunc="sum")
    print("=== Gender × Category Revenue Crosstab ===")
    print(cross, "\n")

    cross.plot(kind="bar", figsize=(10, 6), colormap="Set2", edgecolor="white")
    plt.title("Revenue by Gender and Product Category", fontsize=14, fontweight="bold")
    plt.xlabel("Gender")
    plt.ylabel("Revenue ($)")
    plt.xticks(rotation=0)
    plt.legend(title="Category")
    plt.tight_layout()
    path = os.path.join(VIZ_DIR, "gender_category_crosstab.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[INFO] Saved → {path}")


def top_customers(df: pd.DataFrame, n: int = 10) -> None:
    top = (df.groupby("Customer ID")["Total Amount"]
             .sum()
             .sort_values(ascending=False)
             .head(n))
    print(f"=== Top {n} Customers by Revenue ===")
    print(top, "\n")

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.barh(top.index[::-1], top.values[::-1], color="steelblue")
    ax.set_title(f"Top {n} Customers by Total Revenue", fontsize=14, fontweight="bold")
    ax.set_xlabel("Total Revenue ($)")
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    plt.tight_layout()
    path = os.path.join(VIZ_DIR, "top_customers.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[INFO] Saved → {path}")


if __name__ == "__main__":
    df = load_clean(DATA_PATH)
    gender_analysis(df)
    age_analysis(df)
    age_distribution(df)
    product_category_analysis(df)
    gender_category_crosstab(df)
    top_customers(df)
    print("\n[DONE] Customer & product analysis complete.")
