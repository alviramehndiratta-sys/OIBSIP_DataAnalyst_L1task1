# Exploratory Data Analysis (EDA) on Retail Sales Data

## Project Overview
This project performs Exploratory Data Analysis on a retail sales dataset to uncover patterns, trends, and actionable insights that can help the retail business make informed decisions.

## Dataset
- **Source:** [Kaggle - Retail Sales Dataset](https://www.kaggle.com/datasets/mohammadtalib786/retail-sales-dataset)
- **Records:** 1,000 transactions
- **Period:** January 2023 – January 2024

### Columns
| Column | Description |
|--------|-------------|
| Transaction ID | Unique transaction identifier |
| Date | Date of transaction |
| Customer ID | Unique customer identifier |
| Gender | Customer gender (Male/Female) |
| Age | Customer age |
| Product Category | Category of product (Beauty, Clothing, Electronics) |
| Quantity | Number of items purchased |
| Price per Unit | Price of a single unit |
| Total Amount | Total transaction value |

## Project Structure
```
retail-eda/
│
├── data/
│   └── retail_sales_dataset.csv       # Raw dataset
│
├── notebooks/
│   └── retail_eda.ipynb               # Main EDA notebook
│
├── scripts/
│   ├── 01_data_loading_cleaning.py    # Data loading & cleaning
│   ├── 02_descriptive_statistics.py   # Descriptive statistics
│   ├── 03_time_series_analysis.py     # Time series analysis
│   ├── 04_customer_product_analysis.py# Customer & product analysis
│   └── 05_visualizations.py           # All visualizations
│
├── visualizations/                    # Saved plots (generated on run)
├── outputs/                           # Summary reports (generated on run)
├── requirements.txt
└── README.md
```

## Key Concepts Covered
1. **Data Loading and Cleaning** – Load and validate the retail sales dataset
2. **Descriptive Statistics** – Mean, median, mode, standard deviation
3. **Time Series Analysis** – Sales trends over time
4. **Customer & Product Analysis** – Demographics and purchasing behavior
5. **Visualization** – Bar charts, line plots, heatmaps
6. **Recommendations** – Actionable insights from EDA

## Learning Objectives
- Gain hands-on experience in data cleaning and exploratory data analysis
- Develop skills in interpreting descriptive statistics and time series analysis
- Learn to use data visualization for effective communication of insights

## Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/retail-eda.git
cd retail-eda
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run individual scripts
```bash
python scripts/01_data_loading_cleaning.py
python scripts/02_descriptive_statistics.py
python scripts/03_time_series_analysis.py
python scripts/04_customer_product_analysis.py
python scripts/05_visualizations.py
```

### 4. Or open the notebook
```bash
jupyter notebook notebooks/retail_eda.ipynb
```

## Results & Insights
Run the scripts or notebook to generate:
- Visualizations saved in `/visualizations`
- Summary report saved in `/outputs`

## Requirements
See `requirements.txt` for full dependencies.
