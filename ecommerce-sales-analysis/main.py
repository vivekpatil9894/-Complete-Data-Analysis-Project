"""
E-Commerce Sales Analysis
==========================

A complete, beginner-friendly data analysis pipeline that:
    1. Loads raw sales data from a CSV file
    2. Cleans and validates the data
    3. Calculates key business metrics
    4. Creates visualizations (bar, line, and pie charts)
    5. Writes a written report with insights

Run with:  python main.py
"""

import os
import sys
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# 0. CONFIGURATION
# ---------------------------------------------------------------------------
DATA_PATH = os.path.join("data", "sales_data.csv")
VIZ_DIR = "visualizations"
REPORT_PATH = os.path.join("report", "report.md")

os.makedirs(VIZ_DIR, exist_ok=True)
os.makedirs("report", exist_ok=True)


# ---------------------------------------------------------------------------
# 1. LOAD DATA
# ---------------------------------------------------------------------------
def load_data(path):
    """Load the sales CSV file with basic error handling."""
    try:
        df = pd.read_csv(path)
    except FileNotFoundError:
        print(f"ERROR: Could not find data file at '{path}'.")
        sys.exit(1)
    except pd.errors.EmptyDataError:
        print(f"ERROR: The data file '{path}' is empty.")
        sys.exit(1)

    if df.empty:
        print("ERROR: The dataset contains no rows.")
        sys.exit(1)

    print(f"Loaded {len(df)} rows and {len(df.columns)} columns from '{path}'.")
    return df


# ---------------------------------------------------------------------------
# 2. CLEAN DATA
# ---------------------------------------------------------------------------
def clean_data(df):
    """Clean and validate the raw dataframe."""
    df = df.copy()

    # Required columns check
    required_cols = {"Date", "Product", "Quantity", "Price",
                      "Customer_ID", "Region", "Total_Sales"}
    missing_cols = required_cols - set(df.columns)
    if missing_cols:
        print(f"ERROR: Missing required columns: {missing_cols}")
        sys.exit(1)

    # Convert Date column to datetime
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Drop rows with invalid dates or missing critical values
    before = len(df)
    df = df.dropna(subset=["Date", "Product", "Quantity", "Price", "Total_Sales"])
    after = len(df)
    if before != after:
        print(f"Removed {before - after} rows with missing/invalid values.")

    # Remove duplicate rows
    duplicates = df.duplicated().sum()
    if duplicates:
        df = df.drop_duplicates()
        print(f"Removed {duplicates} duplicate rows.")

    # Remove rows with non-positive quantity or price (data errors)
    invalid_rows = df[(df["Quantity"] <= 0) | (df["Price"] <= 0)]
    if not invalid_rows.empty:
        df = df[(df["Quantity"] > 0) & (df["Price"] > 0)]
        print(f"Removed {len(invalid_rows)} rows with invalid quantity/price.")

    # Verify Total_Sales = Quantity * Price (fix if inconsistent)
    expected_total = df["Quantity"] * df["Price"]
    mismatch = (df["Total_Sales"] != expected_total).sum()
    if mismatch:
        print(f"Fixed {mismatch} rows where Total_Sales did not equal Quantity x Price.")
        df["Total_Sales"] = expected_total

    # Add helper columns for time-based analysis
    df["Month"] = df["Date"].dt.to_period("M")
    df["MonthLabel"] = df["Date"].dt.strftime("%b %Y")

    print(f"Final cleaned dataset: {len(df)} rows.")
    return df


# ---------------------------------------------------------------------------
# 3. ANALYZE DATA
# ---------------------------------------------------------------------------
def analyze_data(df):
    """Calculate key metrics and return them in a dictionary."""
    results = {}

    results["total_revenue"] = df["Total_Sales"].sum()
    results["total_orders"] = len(df)
    results["total_units_sold"] = df["Quantity"].sum()
    results["average_order_value"] = df["Total_Sales"].mean()

    # Sales by product
    results["sales_by_product"] = (
        df.groupby("Product")["Total_Sales"].sum().sort_values(ascending=False)
    )
    results["units_by_product"] = (
        df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)
    )

    # Sales by region
    results["sales_by_region"] = (
        df.groupby("Region")["Total_Sales"].sum().sort_values(ascending=False)
    )

    # Monthly sales trend (ordered chronologically)
    monthly = df.groupby("Month")["Total_Sales"].sum().sort_index()
    monthly.index = monthly.index.astype(str)
    results["monthly_sales"] = monthly

    # Top performers
    results["top_product"] = results["sales_by_product"].idxmax()
    results["top_region"] = results["sales_by_region"].idxmax()

    # Average price per product
    results["avg_price_by_product"] = (
        df.groupby("Product")["Price"].mean().sort_values(ascending=False)
    )

    return results


# ---------------------------------------------------------------------------
# 4. CREATE VISUALIZATIONS
# ---------------------------------------------------------------------------
def create_visualizations(results):
    """Generate and save bar, line, and pie charts."""

    # --- Chart 1: Bar chart - Total sales by product ---
    plt.figure(figsize=(8, 5))
    sales_by_product = results["sales_by_product"]
    bars = plt.bar(sales_by_product.index, sales_by_product.values,
                    color="#4C72B0", edgecolor="black")
    plt.title("Total Sales Revenue by Product", fontsize=14, fontweight="bold")
    plt.xlabel("Product")
    plt.ylabel("Total Sales (₹)")
    plt.xticks(rotation=20)
    for bar in bars:
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
                 f"₹{bar.get_height():,.0f}", ha="center", va="bottom", fontsize=8)
    plt.tight_layout()
    chart1_path = os.path.join(VIZ_DIR, "sales_by_product_bar.png")
    plt.savefig(chart1_path, dpi=150)
    plt.close()
    print(f"Saved bar chart: {chart1_path}")

    # --- Chart 2: Line chart - Monthly sales trend ---
    plt.figure(figsize=(8, 5))
    monthly_sales = results["monthly_sales"]
    plt.plot(monthly_sales.index, monthly_sales.values,
             marker="o", color="#DD8452", linewidth=2)
    plt.title("Monthly Sales Trend", fontsize=14, fontweight="bold")
    plt.xlabel("Month")
    plt.ylabel("Total Sales (₹)")
    plt.grid(True, linestyle="--", alpha=0.5)
    for x, y in zip(monthly_sales.index, monthly_sales.values):
        plt.text(x, y, f"₹{y:,.0f}", ha="center", va="bottom", fontsize=8)
    plt.tight_layout()
    chart2_path = os.path.join(VIZ_DIR, "monthly_sales_line.png")
    plt.savefig(chart2_path, dpi=150)
    plt.close()
    print(f"Saved line chart: {chart2_path}")

    # --- Chart 3: Pie chart - Sales distribution by region ---
    plt.figure(figsize=(7, 7))
    sales_by_region = results["sales_by_region"]
    plt.pie(sales_by_region.values, labels=sales_by_region.index,
            autopct="%1.1f%%", startangle=90,
            colors=["#4C72B0", "#DD8452", "#55A868", "#C44E52"],
            wedgeprops={"edgecolor": "white"})
    plt.title("Sales Distribution by Region", fontsize=14, fontweight="bold")
    plt.tight_layout()
    chart3_path = os.path.join(VIZ_DIR, "sales_by_region_pie.png")
    plt.savefig(chart3_path, dpi=150)
    plt.close()
    print(f"Saved pie chart: {chart3_path}")

    # --- Chart 4 (bonus): Bar chart - Units sold by product ---
    plt.figure(figsize=(8, 5))
    units_by_product = results["units_by_product"]
    plt.bar(units_by_product.index, units_by_product.values,
            color="#55A868", edgecolor="black")
    plt.title("Total Units Sold by Product", fontsize=14, fontweight="bold")
    plt.xlabel("Product")
    plt.ylabel("Units Sold")
    plt.xticks(rotation=20)
    plt.tight_layout()
    chart4_path = os.path.join(VIZ_DIR, "units_by_product_bar.png")
    plt.savefig(chart4_path, dpi=150)
    plt.close()
    print(f"Saved bar chart: {chart4_path}")

    return [chart1_path, chart2_path, chart3_path, chart4_path]


# ---------------------------------------------------------------------------
# 5. GENERATE REPORT
# ---------------------------------------------------------------------------
def generate_report(df, results):
    """Write a markdown report with metrics, tables, and insights."""

    sales_by_product = results["sales_by_product"]
    units_by_product = results["units_by_product"]
    sales_by_region = results["sales_by_region"]
    monthly_sales = results["monthly_sales"]
    avg_price = results["avg_price_by_product"]

    top_product = results["top_product"]
    top_region = results["top_region"]

    # Find best and worst month
    best_month = monthly_sales.idxmax()
    worst_month = monthly_sales.idxmin()

    lines = []
    lines.append("# E-Commerce Sales Analysis Report\n")
    lines.append(f"**Dataset:** `data/sales_data.csv`  ")
    lines.append(f"**Records analyzed:** {len(df)}  ")
    lines.append(f"**Date range:** {df['Date'].min().date()} to {df['Date'].max().date()}\n")

    lines.append("## 1. Key Metrics\n")
    lines.append(f"- **Total Revenue:** ₹{results['total_revenue']:,.0f}")
    lines.append(f"- **Total Orders:** {results['total_orders']}")
    lines.append(f"- **Total Units Sold:** {results['total_units_sold']}")
    lines.append(f"- **Average Order Value:** ₹{results['average_order_value']:,.2f}\n")

    lines.append("## 2. Sales by Product\n")
    lines.append("| Product | Total Sales (₹) | Units Sold | Avg. Price (₹) |")
    lines.append("|---|---|---|---|")
    for product in sales_by_product.index:
        lines.append(
            f"| {product} | {sales_by_product[product]:,.0f} | "
            f"{units_by_product[product]} | {avg_price[product]:,.0f} |"
        )
    lines.append("")
    lines.append("![Sales by Product](../visualizations/sales_by_product_bar.png)")
    lines.append("![Units by Product](../visualizations/units_by_product_bar.png)\n")

    lines.append("## 3. Sales by Region\n")
    lines.append("| Region | Total Sales (₹) | % of Total |")
    lines.append("|---|---|---|")
    total_rev = results["total_revenue"]
    for region in sales_by_region.index:
        pct = sales_by_region[region] / total_rev * 100
        lines.append(f"| {region} | {sales_by_region[region]:,.0f} | {pct:.1f}% |")
    lines.append("")
    lines.append("![Sales by Region](../visualizations/sales_by_region_pie.png)\n")

    lines.append("## 4. Monthly Sales Trend\n")
    lines.append("| Month | Total Sales (₹) |")
    lines.append("|---|---|")
    for month, value in monthly_sales.items():
        lines.append(f"| {month} | {value:,.0f} |")
    lines.append("")
    lines.append("![Monthly Sales Trend](../visualizations/monthly_sales_line.png)\n")
    lines.append(
        "> Note: April 2024 only contains a partial month of data (data ends "
        f"{df['Date'].max().date()}), so its total is naturally lower and is not "
        "directly comparable to a full month.\n"
    )

    lines.append("## 5. Insights\n")
    lines.append(
        f"1. **{top_product}** is the best-selling product by revenue, generating "
        f"₹{sales_by_product[top_product]:,.0f} "
        f"({sales_by_product[top_product] / total_rev * 100:.1f}% of total revenue)."
    )
    lines.append(
        f"2. The **{top_region}** region contributes the most revenue, with "
        f"₹{sales_by_region[top_region]:,.0f} "
        f"({sales_by_region[top_region] / total_rev * 100:.1f}% of the total)."
    )
    lines.append(
        f"3. Sales peaked in **{best_month}** (₹{monthly_sales[best_month]:,.0f}) "
        f"and were lowest in **{worst_month}** (₹{monthly_sales[worst_month]:,.0f}), "
        f"indicating a noticeable difference in monthly performance."
    )
    lines.append(
        f"4. The average order value across all transactions is "
        f"₹{results['average_order_value']:,.2f}, which can serve as a benchmark "
        f"for evaluating future promotions or discounts."
    )
    lines.append(
        f"5. The most expensive product on average is "
        f"**{avg_price.idxmax()}** (avg. ₹{avg_price.max():,.0f}), while the "
        f"most affordable is **{avg_price.idxmin()}** (avg. ₹{avg_price.min():,.0f}). "
        f"Pricing strategy could be reviewed across these categories."
    )
    lines.append("")

    lines.append("## 6. Recommendations\n")
    lines.append(
        f"- Focus marketing and inventory planning on **{top_product}**, "
        f"since it drives the largest share of revenue."
    )
    lines.append(
        f"- Investigate why the **{worst_month}** period underperformed and consider "
        f"running targeted promotions during slower months."
    )
    lines.append(
        f"- Explore growth opportunities in regions other than **{top_region}**, "
        f"as they currently contribute a smaller share of total sales."
    )
    lines.append("")

    with open(REPORT_PATH, "w") as f:
        f.write("\n".join(lines))

    print(f"Saved report: {REPORT_PATH}")


# ---------------------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------------------
def main():
    print("=" * 60)
    print("E-COMMERCE SALES ANALYSIS")
    print("=" * 60)

    df_raw = load_data(DATA_PATH)
    df_clean = clean_data(df_raw)
    results = analyze_data(df_clean)

    print("\n--- KEY METRICS ---")
    print(f"Total Revenue:        ₹{results['total_revenue']:,.0f}")
    print(f"Total Orders:         {results['total_orders']}")
    print(f"Total Units Sold:     {results['total_units_sold']}")
    print(f"Average Order Value:  ₹{results['average_order_value']:,.2f}")
    print(f"Top Product:          {results['top_product']}")
    print(f"Top Region:           {results['top_region']}")

    create_visualizations(results)
    generate_report(df_clean, results)

    print("\nAnalysis complete! Check the 'visualizations/' and 'report/' folders.")


if __name__ == "__main__":
    main()
