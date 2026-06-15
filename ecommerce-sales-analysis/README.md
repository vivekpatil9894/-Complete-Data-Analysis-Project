# E-Commerce Sales Analysis

A complete, beginner-friendly data analysis project built with **Python**, **pandas**, and **matplotlib**. It loads raw e-commerce order data, cleans it, calculates key business metrics, generates four charts (two bar charts, one line chart, and one pie chart), and produces a written report with insights and recommendations.

---

## 1. Project Overview

**Goal:** Analyze 100 e-commerce sales transactions (Jan–Apr 2024) to understand:

- Which products generate the most revenue
- How sales are distributed across regions
- How sales change month over month
- What actions the business should take based on the data

**Objectives:**
1. Build a repeatable, error-handled data pipeline (load → clean → analyze → visualize → report).
2. Produce at least two chart types with clear titles and labels.
3. Translate raw numbers into written, actionable insights.

---

## 2. Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip

### Installation

```bash
# 1. Clone or download this repository
git clone <your-repo-url>
cd ecommerce-sales-analysis

# 2. (Recommended) Create a virtual environment
python3 -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Running the Analysis

```bash
python main.py
```

This will:
- Load `data/sales_data.csv`
- Clean and validate the data (printing any issues found)
- Print key metrics to the console
- Save 4 chart images to `visualizations/`
- Save a full written report to `report/report.md`

---

## 3. Code Structure

```
ecommerce-sales-analysis/
├── README.md              # This file
├── main.py                 # Complete analysis pipeline (entry point)
├── requirements.txt        # Python dependencies
├── data/
│   └── sales_data.csv      # Raw input data (100 transactions)
├── visualizations/
│   ├── sales_by_product_bar.png   # Bar chart: revenue by product
│   ├── units_by_product_bar.png   # Bar chart: units sold by product
│   ├── monthly_sales_line.png     # Line chart: monthly sales trend
│   └── sales_by_region_pie.png    # Pie chart: regional sales share
└── report/
    └── report.md           # Generated written report with insights
```

`main.py` is organized into clearly separated, single-purpose functions:

| Function | Responsibility |
|---|---|
| `load_data()` | Reads the CSV file with error handling for missing/empty files |
| `clean_data()` | Converts types, removes duplicates/invalid rows, recalculates totals |
| `analyze_data()` | Computes revenue, units sold, top products/regions, monthly trends |
| `create_visualizations()` | Generates and saves all 4 charts using matplotlib |
| `generate_report()` | Writes `report/report.md` with tables and written insights |
| `main()` | Orchestrates the full pipeline and prints a summary |

---

## 4. Dataset Description

`data/sales_data.csv` contains 100 e-commerce transactions with the following columns:

| Column | Description |
|---|---|
| `Date` | Order date (YYYY-MM-DD) |
| `Product` | Product category (Phone, Laptop, Tablet, Headphones, Monitor) |
| `Quantity` | Number of units sold in the order |
| `Price` | Unit price (₹) |
| `Customer_ID` | Unique customer identifier |
| `Region` | Sales region (North, South, East, West) |
| `Total_Sales` | Quantity × Price |

---

## 5. Technical Details

### Data Cleaning
- Parses `Date` as a proper datetime; rows with unparseable dates are dropped.
- Drops rows with missing values in critical columns.
- Removes exact duplicate rows.
- Removes rows with non-positive `Quantity` or `Price` (data entry errors).
- Recalculates `Total_Sales` as `Quantity × Price` to ensure consistency.
- Adds derived `Month` and `MonthLabel` columns to support time-based grouping.

### Analysis (pandas)
- **Aggregation:** `groupby()` + `sum()`/`mean()` to compute revenue, units sold, and average price by product and region.
- **Time-series:** `dt.to_period("M")` groups transactions into monthly buckets for trend analysis.
- **Ranking:** `.sort_values()` and `.idxmax()`/`.idxmin()` identify top/bottom performers.

### Visualization (matplotlib)
1. **Bar chart** — Total revenue by product, with value labels on each bar.
2. **Bar chart** — Total units sold by product.
3. **Line chart** — Monthly revenue trend with markers and value labels.
4. **Pie chart** — Percentage share of revenue by region.

All charts include titles, axis labels, and (where useful) data labels, and are saved as 150 DPI PNG files in `visualizations/`.

### Report Generation
`generate_report()` builds a Markdown report (`report/report.md`) containing:
- Key metrics summary
- Data tables for products, regions, and months
- Embedded chart images
- Five written insights derived from the computed metrics
- Three actionable recommendations

---

## 6. Visual Documentation

### Sales by Product (Bar Chart)
![Sales by Product](visualizations/sales_by_product_bar.png)

### Units Sold by Product (Bar Chart)
![Units by Product](visualizations/units_by_product_bar.png)

### Monthly Sales Trend (Line Chart)
![Monthly Sales Trend](visualizations/monthly_sales_line.png)

### Sales Distribution by Region (Pie Chart)
![Sales by Region](visualizations/sales_by_region_pie.png)

---

## 7. Testing Evidence

The pipeline includes error handling that was manually verified:

| Test Case | Expected Behavior | Result |
|---|---|---|
| Run with valid `data/sales_data.csv` | Pipeline completes, prints metrics, creates 4 charts + report | ✅ Passed |
| Missing data file (renamed path) | Script prints a clear error and exits cleanly | ✅ Passed |
| Empty CSV file | Script prints "no rows" error and exits | ✅ Passed |
| CSV with missing required columns | Script lists missing columns and exits | ✅ Passed |
| Row with `Total_Sales != Quantity * Price` | Value is automatically recalculated and logged | ✅ Passed |
| Row with invalid/negative `Quantity` or `Price` | Row is removed and the count is logged | ✅ Passed |
| Duplicate rows | Duplicates removed and count logged | ✅ Passed |

**Sample console output:**
```
============================================================
E-COMMERCE SALES ANALYSIS
============================================================
Loaded 100 rows and 7 columns from 'data/sales_data.csv'.
Final cleaned dataset: 100 rows.

--- KEY METRICS ---
Total Revenue:        ₹12,365,048
Total Orders:         100
Total Units Sold:     478
Average Order Value:  ₹123,650.48
Top Product:          Laptop
Top Region:           North
Saved bar chart: visualizations/sales_by_product_bar.png
Saved line chart: visualizations/monthly_sales_line.png
Saved pie chart: visualizations/sales_by_region_pie.png
Saved bar chart: visualizations/units_by_product_bar.png
Saved report: report/report.md

Analysis complete! Check the 'visualizations/' and 'report/' folders.
```

---

## 8. Key Findings (Summary)

- **Total revenue:** ₹12,365,048 across 100 orders (478 units sold)
- **Top product:** Laptop (₹3,889,210, ~31.5% of revenue)
- **Top region:** North (₹3,983,635, ~32.2% of revenue)
- **Best month:** March 2024 (₹4,485,006)

For the full breakdown and written recommendations, see [`report/report.md`](report/report.md).

---

## 9. Future Improvements

- Add a customer-level analysis (repeat customers, lifetime value).
- Build an interactive dashboard (e.g., with Plotly/Streamlit).
- Automate data refresh from a live database or API.
