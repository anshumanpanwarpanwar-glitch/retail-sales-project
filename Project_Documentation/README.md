# Retail Sales Portfolio Project

This project cleans and analyzes a 9,994-row retail transaction dataset and prepares
portfolio outputs for Excel, SQL, Python, Power BI, and GitHub.

## Folder structure

- `01_Dataset` - source CSV files
- `02_Excel_Cleaning` - cleaned dataset for Excel/PivotTables
- `03_Python_Analysis` - cleaning script and analysis summaries
- `SQL_Analysis` - MySQL business-analysis queries
- `04_PowerBI_Dashboard` - dashboard specification
- `Project_Documentation` - project notes and README

## Data cleaning

The source contains mixed date formats. Dates are interpreted as US `MM/DD/YYYY`
because the source is the Superstore dataset. Blank source values were checked;
there are no null values in the source. Duplicate rows and invalid numeric rows
are removed. Derived fields include order year/month, profit margin percentage,
and shipping days.

Run the Python analysis:

```powershell
python 03_Python_Analysis/retail_analysis.py
```

## Analysis completed

- KPI summary
- Monthly sales, profit, and order trend
- Region, category, segment, and customer summaries
- SQL queries for sales, profit, customer, trend, and loss analysis

## Power BI build

Use `Retail_Sales_Cleaned.csv` as the model source. Recommended dashboard pages:

1. Executive overview: sales, profit, profit margin, orders, customers.
2. Region/category: sales/profit charts and filters.
3. Trend: monthly sales and profit line chart.
4. Customer analysis: top customers and loss-making segments.

Create slicers for year, region, segment, category, and sub-category.

## GitHub

Commit the dataset documentation, SQL queries, Python script/notebook outputs,
dashboard screenshots, and this README. Do not commit database credentials or
private Power BI service files.
