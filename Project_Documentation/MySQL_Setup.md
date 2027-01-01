# MySQL Setup

## 1. Create the table

Run `SQL_Analysis/create_retail_sales_table.sql` in MySQL Workbench.

## 2. Import the cleaned CSV

Use **Table Data Import Wizard**:

1. Select the `retail_sales` table.
2. Browse to `02_Excel_Cleaning/Retail_Sales_Cleaned.csv`.
3. Select `UTF-8` encoding.
4. Map CSV headers to table columns.
5. Confirm that `Order Date` and `Ship Date` are imported as dates.
6. Import and verify 9,994 rows.

The CSV contains derived fields after `Profit`; import the source columns only
or map the extra fields to temporary columns. The table schema above is for the
core 21 source fields.

## 3. Run analysis

Run `SQL_Analysis/retail_sales_queries.sql` after import.
