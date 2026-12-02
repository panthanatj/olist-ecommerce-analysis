# Olist E-commerce Analysis

I analyzed 96,478 delivered orders from Olist, a Brazilian online marketplace, using SQL, Python and Excel.

## Business problem
Olist is a Brazilian online marketplace. Management wants to know where revenue comes from, how delivery performance affects customer satisfaction, and whether customers come back.

## Questions
1. Which product categories and states generate the most revenue?
2. How often are deliveries late, and do late deliveries lower review scores?
3. What share of customers order more than once?
4. Does higher freight cost hurt review scores?

## What I found
This covers delivered orders from September 2016 to August 2018. It shows what goes together in the data, not what causes what.

**Where the money comes from.** The marketplace made about 13.2M BRL in product sales, and the average order was 137.04 BRL. No single category dominates: health_beauty, watches_gifts and bed_bath_table are the biggest, but together they are only 25.9% of revenue. Location matters more. São Paulo alone is 38.3% of revenue, and with Rio de Janeiro and Minas Gerais it reaches 63.3%.

**Late deliveries.** About 8 in 100 orders (8.1%) arrived after the estimated date, and the average delivery took 12.6 days. The effect on reviews was the biggest thing I found: late orders averaged 2.57 stars and on-time orders averaged 4.29. The problem is worst in the Northeast, where Alagoas (23.9%), Maranhão (19.7%) and Piauí (16.0%) have the highest late rates.

**Repeat customers.** Only 3.0% of customers ordered more than once, and they brought in 5.5% of revenue. Almost everyone buys once and never returns, so the business depends on finding new customers.

**Freight and reviews.** I expected high shipping costs to hurt reviews, but the effect is tiny. Average scores slip from 4.21 to 4.11 as freight grows from under 10% to over 50% of the item price. When I split orders into late and on-time, the gap was only about 0.05 in both groups. Late delivery matters far more than shipping cost.

## How I worked
1. **Asked first.** I wrote the four questions before opening the data.
2. **Inspected the raw data.** I profiled all 9 tables for duplicates, data types, missing values and repeated keys.
3. **Cleaned it in code.** The raw files stay untouched, and every change is logged in `docs/cleaning_log.txt`:
   - Removed 261,831 duplicate rows from the geolocation table
   - Kept only the latest review for the 547 orders that had more than one
   - Converted text columns to real dates
   - Labeled 610 products with no category as `unknown` and added 2 missing category translations
4. **Checked the cleaning.** A script confirms the row counts after cleaning, and the Excel totals match my SQL results.
5. **Analyzed in SQL.** Joins, CTEs and window functions, with one file per question.
6. **Summarized in Excel.** A KPI sheet, a pivot table and charts.
7. **Next:** statistical tests and customer segmentation in Python, then a Power BI dashboard.

## Tools
SQL (SQLite), Python (pandas), Excel, Power BI (in progress)

## Project structure
```
python/      profiling, cleaning, loading and export scripts (run in order 01 to 06)
sql/         analysis queries, one file per question
excel/       summary tables and olist_summary.xlsx
docs/        data notes and cleaning log
dashboards/  Power BI dashboard (coming soon)
```

## How to reproduce
1. Download "Brazilian E-Commerce Public Dataset by Olist" from Kaggle
2. Put the 9 CSV files in `data/raw/`
3. Run the scripts in `python/` in numeric order
4. Open `data/olist_clean.db` and run the files in `sql/`

The data files are not included in this repo.

## Key documents
- `docs/data_notes.md`: data issues, decisions and findings
- `docs/cleaning_log.txt`: what was changed and why

## Status
Ask, Prepare, Clean, SQL analysis and Excel are done. Python analysis and the Power BI dashboard are next.