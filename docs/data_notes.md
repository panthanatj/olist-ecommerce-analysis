## Analysis rules
- Use only orders with status 'delivered' for revenue and delivery analysis.
- Revenue = sum of price from order_items. Freight is reported separately.
- Currency: Brazilian reais (BRL).
- Delivery-time analysis also excludes orders with no delivery date.

## Findings: Revenue (question 1)
- 96,478 delivered orders, 13.2M BRL product revenue, average order value 137.04 BRL.
- Top 3 categories (health_beauty, watches_gifts, bed_bath_table) = 25.8% of revenue; top 10 = 62.4%.
- SP, RJ and MG = 63.3% of revenue. SP alone = 38.3% of revenue but 42.0% of orders (lower average order value).

## Findings: Delivery (question 2)
- 96,470 delivered orders with a delivery date. Average delivery time 12.6 days; 8.1% delivered after the estimated date.
- Highest late rates: AL 23.9%, MA 19.7%, PI 16.0%, CE 15.3%, SE 15.2% (states with 100+ orders). Northeast states are the weak spot.
- Late orders average a review score of 2.57 vs 4.29 for on-time orders (gap of 1.72 points).
- Late rate and delivery time differ: AM is slowest (26.4 days) but only 4.1% late; SP is fastest (8.8 days).

## Findings: Repeat customers (question 3)
- 93,358 unique customers with delivered orders; 2,801 (3.0%) ordered more than once.
- Repeat customers generate 5.5% of revenue (about 260 BRL each vs about 138 BRL for one-time customers).
- 92% of repeat customers ordered exactly twice; the maximum is 15 orders from one customer.
- Caveat: about two years of data, so lifetime repeat behavior is unknown.