from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "01_Dataset" / "Retail_Sales.csv"
CLEAN_DIR = ROOT / "02_Excel_Cleaning"
ANALYSIS_DIR = ROOT / "03_Python_Analysis"


def load_and_clean() -> pd.DataFrame:
    df = pd.read_csv(INPUT, encoding="utf-8-sig")
    df = df.drop(columns=["Cleaned Order Date"], errors="ignore")
    df["Order Date"] = pd.to_datetime(df["Order Date"], format="mixed", dayfirst=False)
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="mixed", dayfirst=False)

    if df.duplicated().any():
        df = df.drop_duplicates()
    df = df.dropna(subset=["Order Date", "Ship Date", "Sales", "Profit"])
    df = df[(df["Sales"] >= 0) & (df["Quantity"] > 0) & (df["Discount"].between(0, 1))]

    df["Order Year"] = df["Order Date"].dt.year
    df["Order Month"] = df["Order Date"].dt.to_period("M").astype(str)
    df["Profit Margin %"] = np.where(
        df["Sales"] != 0, df["Profit"] / df["Sales"] * 100, 0
    )
    df["Shipping Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
    return df


def write_analysis(df: pd.DataFrame) -> None:
    df.to_csv(
        CLEAN_DIR / "Retail_Sales_Cleaned.csv",
        index=False,
        date_format="%Y-%m-%d",
    )

    kpis = pd.DataFrame(
        [
            ["Total Sales", df["Sales"].sum()],
            ["Total Profit", df["Profit"].sum()],
            ["Profit Margin %", df["Profit"].sum() / df["Sales"].sum() * 100],
            ["Total Orders", df["Order ID"].nunique()],
            ["Total Customers", df["Customer ID"].nunique()],
            ["Average Order Value", df["Sales"].sum() / df["Order ID"].nunique()],
            ["Average Shipping Days", df["Shipping Days"].mean()],
        ],
        columns=["Metric", "Value"],
    )
    kpis.to_csv(ANALYSIS_DIR / "kpi_summary.csv", index=False)

    summaries = {
        "monthly_sales": df.groupby("Order Month", as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique")),
        "region_analysis": df.groupby("Region", as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique")),
        "category_analysis": df.groupby("Category", as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique")),
        "segment_analysis": df.groupby("Segment", as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique")),
        "customer_analysis": df.groupby(["Customer ID", "Customer Name"], as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique"))
        .sort_values("Sales", ascending=False),
    }
    for name, summary in summaries.items():
        summary.to_csv(ANALYSIS_DIR / f"{name}.csv", index=False)


def main() -> None:
    df = load_and_clean()
    write_analysis(df)
    print(f"Cleaned rows: {len(df):,}")
    print(f"Date range: {df['Order Date'].min().date()} to {df['Order Date'].max().date()}")
    print(f"Sales: {df['Sales'].sum():,.2f}")
    print(f"Profit: {df['Profit'].sum():,.2f}")


if __name__ == "__main__":
    main()
