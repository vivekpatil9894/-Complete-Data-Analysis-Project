# E-Commerce Sales Analysis Report

**Dataset:** `data/sales_data.csv`  
**Records analyzed:** 100  
**Date range:** 2024-01-01 to 2024-04-09

## 1. Key Metrics

- **Total Revenue:** ₹12,365,048
- **Total Orders:** 100
- **Total Units Sold:** 478
- **Average Order Value:** ₹123,650.48

## 2. Sales by Product

| Product | Total Sales (₹) | Units Sold | Avg. Price (₹) |
|---|---|---|---|
| Laptop | 3,889,210 | 136 | 27,652 |
| Tablet | 2,884,340 | 127 | 24,177 |
| Phone | 2,859,394 | 101 | 27,379 |
| Headphones | 1,384,033 | 48 | 28,692 |
| Monitor | 1,348,071 | 66 | 20,710 |

![Sales by Product](../visualizations/sales_by_product_bar.png)
![Units by Product](../visualizations/units_by_product_bar.png)

## 3. Sales by Region

| Region | Total Sales (₹) | % of Total |
|---|---|---|
| North | 3,983,635 | 32.2% |
| South | 3,737,852 | 30.2% |
| East | 2,519,639 | 20.4% |
| West | 2,123,922 | 17.2% |

![Sales by Region](../visualizations/sales_by_region_pie.png)

## 4. Monthly Sales Trend

| Month | Total Sales (₹) |
|---|---|
| 2024-01 | 4,120,524 |
| 2024-02 | 2,656,050 |
| 2024-03 | 4,485,006 |
| 2024-04 | 1,103,468 |

![Monthly Sales Trend](../visualizations/monthly_sales_line.png)

> Note: April 2024 only contains a partial month of data (data ends 2024-04-09), so its total is naturally lower and is not directly comparable to a full month.

## 5. Insights

1. **Laptop** is the best-selling product by revenue, generating ₹3,889,210 (31.5% of total revenue).
2. The **North** region contributes the most revenue, with ₹3,983,635 (32.2% of the total).
3. Sales peaked in **2024-03** (₹4,485,006) and were lowest in **2024-04** (₹1,103,468), indicating a noticeable difference in monthly performance.
4. The average order value across all transactions is ₹123,650.48, which can serve as a benchmark for evaluating future promotions or discounts.
5. The most expensive product on average is **Headphones** (avg. ₹28,692), while the most affordable is **Monitor** (avg. ₹20,710). Pricing strategy could be reviewed across these categories.

## 6. Recommendations

- Focus marketing and inventory planning on **Laptop**, since it drives the largest share of revenue.
- Investigate why the **2024-04** period underperformed and consider running targeted promotions during slower months.
- Explore growth opportunities in regions other than **North**, as they currently contribute a smaller share of total sales.
