## Analysis rules
- Use only orders with status 'delivered' for revenue and delivery analysis.
- Revenue = sum of price from order_items. Freight is reported separately.
- Currency: Brazilian reais (BRL).
- Delivery-time analysis also excludes orders with no delivery date.

## Findings: Revenue (question 1)
- 96,478 delivered orders, 13.2M BRL product revenue, average order value 137.04 BRL.
- Top 3 categories (health_beauty, watches_gifts, bed_bath_table) = 25.9% of revenue; top 10 = 62.4%.
- SP, RJ and MG = 63.3% of revenue. SP alone = 38.3% of revenue but 42.0% of orders (lower average order value).

## Findings: Delivery (question 2)
- 96,470 delivered orders with a delivery date. Average delivery time 12.6 days; 8.1% delivered after the estimated date.
- Highest late rates: AL 23.9%, MA 19.7%, PI 16.0%, CE 15.3%, SE 15.2% (states with 100+ orders). Northeast states are the weak spot.
- Late orders average a review score of 2.57 vs 4.29 for on-time orders (gap of 1.73 points).
- Late rate and delivery time differ: AM is slowest (26.4 days) but only 4.1% late; SP is fastest (8.8 days).

## Findings: Repeat customers (question 3)
- 93,358 unique customers with delivered orders; 2,801 (3.0%) ordered more than once.
- Repeat customers generate 5.5% of revenue (about 260 BRL each vs about 138 BRL for one-time customers).
- 92% of repeat customers ordered exactly twice; the maximum is 15 orders from one customer.
- Caveat: about two years of data, so lifetime repeat behavior is unknown.

## Findings: Freight and reviews (question 4)
- Review score falls slightly as freight share of item price rises: 4.21 (under 10%) to 4.11 (50% or more), a drop of 0.10.
- Within on-time orders, high freight (20%+ of price) scores 4.27 vs 4.32 for low freight; within late orders, 2.54 vs 2.59. The gap is about 0.05 in both groups.
- Late delivery has a far larger link to review scores (gap of about 1.7 points) than freight cost.
- Association only, not proof of cause.

## Python findings
- Late vs on-time review scores: 2.57 vs 4.29 (difference 1.73 stars). 46.2% of late orders get 1 star vs 6.6% of on-time orders. Mann-Whitney U p < 0.001; a random on-time order scores higher than a random late one 77.7% of the time.
- All 9 Northeast states have late rates above 10%. RJ (13.5%) and ES (12.2%) are also high. SP is low at 5.9%, which pulls the national average (8.1%) down.

## Customer segments (RFM-style, rule-based)
- Standard quintile RFM does not work here: 97% of customers ordered once, so frequency barely varies. Used rules instead: repeat = 2+ orders; recent = last purchase within 180 days of the end of the data; big spender = top 25% of one-time customers (149.9 BRL or more). The 180 days and top 25% are my own choices.
- Lapsed big spenders: 13,622 customers (14.6%), 34.8% of revenue, about 337 BRL each. Recent big spenders: 9,598 customers, 24.8% of revenue.
- Lapsed one-time: 40,064 customers (42.9%) but only 20.6% of revenue (about 68 BRL each).
- Repeat customers average 260 BRL in total, less than a one-time big spender.
- "Lapsed" only means no purchase in the last 180 days of a two-year dataset, so it does not prove the customer is lost.