# Olist E-commerce Analysis

I analyzed 96,478 delivered orders from Olist, a Brazilian online marketplace, using SQL, Python, Excel and Power BI.

## Business problem
Olist is a Brazilian online marketplace. Management wants to know where revenue comes from, how delivery performance affects customer satisfaction, and whether customers come back.

## Questions
1. Which product categories and states generate the most revenue?
2. How often are deliveries late, and do late deliveries lower review scores?
3. What share of customers order more than once?
4. Does higher freight cost hurt review scores?

## Dashboard
I built a three-page Power BI dashboard so anyone can look at the numbers by state. To check it, I filtered to São Paulo and Rio de Janeiro and compared the cards with my SQL results. For São Paulo it shows 5,067,633.16 BRL from 40,501 orders, and for Rio de Janeiro 1,759,651.13 BRL from 12,350 orders. Both match.

**Overview:** total revenue, orders, average order value and late delivery rate, plus the monthly revenue trend and the top 10 categories.

![Dashboard overview](docs/charts/dashboard_overview.png)

**Delivery and reviews:** late delivery rate for each state, and the average review score for late and on-time orders (2.57 vs 4.29).

![Dashboard delivery and reviews](docs/charts/dashboard_delivery.png)

**Freight and reviews:** review scores for five freight groups, split into late and on-time orders. Scores drop only about 0.1 stars as freight rises, while lateness costs about 1.7 stars.

![Dashboard freight and reviews](docs/charts/dashboard_freight.png)

The file is `dashboards/olist_dashboard.pbix` (open it with Power BI Desktop).

## What I found
This covers delivered orders from September 2016 to August 2018. It shows what goes together in the data, not what causes what.

**Where the money comes from.** The marketplace made about 13.2M BRL in product sales, and the average order was 137.04 BRL. No single category dominates: health_beauty, watches_gifts and bed_bath_table are the biggest, but together they are only 25.9% of revenue. Location matters more. São Paulo alone is 38.3% of revenue, and with Rio de Janeiro and Minas Gerais it reaches 63.3%.

**Late deliveries.** About 8 in 100 orders (8.1%) arrived after the estimated date, and the average delivery took 12.6 days. The effect on reviews was the biggest thing I found: late orders averaged 2.57 stars and on-time orders averaged 4.29. Almost half of late orders (46%) got a 1-star review, compared with 7% of on-time orders. A Mann-Whitney test says this gap is not chance (p < 0.001), and a random on-time order scores higher than a random late one 78% of the time.

![Review scores, late vs on-time](docs/charts/review_score_late_vs_ontime.png)

**Where deliveries are late.** All nine Northeast states have late rates above 10%, and Alagoas is the worst at 23.9%. It is not only the Northeast: Rio de Janeiro is at 13.5%, and it is the second-biggest state by revenue. São Paulo is only 5.9% late, and because it has so many orders it pulls the national average down to 8.1%. So the average hides how bad it is outside São Paulo.

![Late delivery rate by state](docs/charts/late_rate_by_state.png)

**Repeat customers.** Only 3.0% of customers ordered more than once, and they brought in 5.5% of revenue. Almost everyone buys once and never returns, so the business depends on finding new customers.

**Customer segments.** Because 97% of customers bought only once, the usual RFM scoring did not work (there is almost no variation in frequency). I used simple rules instead: repeat buyers, recent or lapsed (last purchase within 180 days of the end of the data), and big spenders (the top 25% of one-time buyers, 149.90 BRL or more). The most valuable group is the "lapsed big spenders": 14.6% of customers who bought once, spent about 337 BRL on average, and have not come back. They account for 34.8% of revenue, which makes them a natural group for a win-back offer. "Lapsed" only means no purchase in the last 180 days, so I would test an offer on a small group before assuming it works.

![Customer segments](docs/charts/customer_segments.png)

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
7. **Explored in Python.** A notebook with charts, a significance test for the review gap, and customer segments.
8. **Built a dashboard in Power BI.** Two tables from the clean database, a one-to-many relationship, DAX measures for revenue, orders, average order value and late delivery rate, and three pages. I tested the filters against my SQL numbers.

## Tools
SQL (SQLite), Python (pandas, seaborn, scipy), Excel, Power BI (DAX)

## Project structure
```
python/      profiling, cleaning, loading and export scripts (01 to 06, 08) and the analysis notebook (07)
sql/         analysis queries, one file per question
excel/       summary tables and olist_summary.xlsx
dashboards/  Power BI dashboard (olist_dashboard.pbix)
docs/        data notes, cleaning log and charts
```
## How to reproduce
1. Download "Brazilian E-Commerce Public Dataset by Olist" from Kaggle
2. Put the 9 CSV files in `data/raw/`
3. Run the scripts `01` to `06` in `python/` in numeric order
4. Open `data/olist_clean.db` and run the files in `sql/`
5. Open `python/07_analysis.ipynb` and run all cells
6. Run `python/08_export_for_powerbi.py` to rebuild the dashboard tables

The raw data files are not included in this repo. The Power BI file contains an order-level extract built from them.

## Data source
Olist Brazilian E-Commerce Public Dataset, published on Kaggle.

## Key documents
- `docs/data_notes.md`: data issues, decisions and findings
- `docs/cleaning_log.txt`: what was changed and why

## Status
Ask, Prepare, Clean, SQL analysis, Excel, Python and the Power BI dashboard are done.