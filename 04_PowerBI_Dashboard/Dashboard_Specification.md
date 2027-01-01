# Power BI Dashboard Specification

## Source

Import `02_Excel_Cleaning/Retail_Sales_Cleaned.csv`.

## KPIs

- Total Sales
- Total Profit
- Profit Margin %
- Total Orders
- Total Customers
- Average Order Value
- Average Shipping Days

## Visuals

- Sales and profit KPI cards
- Monthly sales/profit line chart
- Sales and profit by region bar chart
- Sales and profit by category bar chart
- Segment donut chart
- Top 10 customers table
- Loss-making sub-category table

## Slicers

Order Year, Region, Segment, Category, Sub-Category, Ship Mode

## Notes

Use `Order Date` as the date table relationship key and format all dates as
`YYYY-MM-DD`. Add a calendar table before publishing for time-intelligence.
