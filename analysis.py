"""
E-Commerce Sales EDA using Python + SQLite
Author: Neel Parmar
"""

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import warnings
warnings.filterwarnings("ignore")

# ── 1. Generate synthetic e-commerce dataset ─────────────────────────────────
import numpy as np
np.random.seed(42)

n = 2000
categories     = ["Electronics", "Clothing", "Books", "Home & Kitchen", "Sports"]
regions        = ["North", "South", "East", "West"]
payment_methods= ["Credit Card", "UPI", "Net Banking", "Cash on Delivery"]
statuses       = ["Delivered", "Returned", "Cancelled", "Pending"]
status_weights = [0.70, 0.12, 0.10, 0.08]

dates = pd.date_range("2023-01-01", "2024-12-31", periods=n)

df = pd.DataFrame({
    "order_id"      : range(1001, 1001 + n),
    "order_date"    : dates,
    "category"      : np.random.choice(categories, n),
    "region"        : np.random.choice(regions, n),
    "payment_method": np.random.choice(payment_methods, n),
    "status"        : np.random.choice(statuses, n, p=status_weights),
    "quantity"      : np.random.randint(1, 6, n),
    "unit_price"    : np.round(np.random.uniform(100, 5000, n), 2),
    "discount_pct"  : np.random.choice([0, 5, 10, 15, 20], n),
})
df["revenue"] = np.round(
    df["quantity"] * df["unit_price"] * (1 - df["discount_pct"] / 100), 2
)
df["month"] = df["order_date"].dt.to_period("M").astype(str)
df["year"]  = df["order_date"].dt.year

df.to_csv("data/ecommerce_orders.csv", index=False)
print(f"Dataset created: {len(df)} rows\n")

# ── 2. Load into SQLite ───────────────────────────────────────────────────────
conn = sqlite3.connect("data/ecommerce.db")
df.to_sql("orders", conn, if_exists="replace", index=False)
print("Data loaded into SQLite.\n")

# ── 3. SQL Queries ────────────────────────────────────────────────────────────

queries = {
    "Total Revenue & Orders": """
        SELECT
            COUNT(order_id)            AS total_orders,
            ROUND(SUM(revenue), 2)     AS total_revenue,
            ROUND(AVG(revenue), 2)     AS avg_order_value
        FROM orders
        WHERE status = 'Delivered'
    """,

    "Revenue by Category": """
        SELECT
            category,
            COUNT(order_id)            AS orders,
            ROUND(SUM(revenue), 2)     AS revenue,
            ROUND(AVG(discount_pct),1) AS avg_discount_pct
        FROM orders
        WHERE status = 'Delivered'
        GROUP BY category
        ORDER BY revenue DESC
    """,

    "Revenue by Region": """
        SELECT
            region,
            COUNT(order_id)        AS orders,
            ROUND(SUM(revenue), 2) AS revenue
        FROM orders
        WHERE status = 'Delivered'
        GROUP BY region
        ORDER BY revenue DESC
    """,

    "Monthly Revenue Trend": """
        SELECT
            month,
            ROUND(SUM(revenue), 2) AS monthly_revenue,
            COUNT(order_id)        AS monthly_orders
        FROM orders
        WHERE status = 'Delivered'
        GROUP BY month
        ORDER BY month
    """,

    "Order Status Breakdown": """
        SELECT
            status,
            COUNT(order_id)                                    AS count,
            ROUND(COUNT(order_id) * 100.0 / (SELECT COUNT(*) FROM orders), 1) AS pct
        FROM orders
        GROUP BY status
        ORDER BY count DESC
    """,

    "Top 5 High-Value Categories (avg revenue > 1500)": """
        SELECT
            category,
            payment_method,
            ROUND(AVG(revenue), 2) AS avg_revenue,
            COUNT(order_id)        AS orders
        FROM orders
        WHERE status = 'Delivered'
        GROUP BY category, payment_method
        HAVING avg_revenue > 1500
        ORDER BY avg_revenue DESC
        LIMIT 5
    """,

    "Return Rate by Category": """
        SELECT
            category,
            COUNT(CASE WHEN status = 'Returned' THEN 1 END) AS returned,
            COUNT(order_id)                                  AS total,
            ROUND(
                COUNT(CASE WHEN status = 'Returned' THEN 1 END) * 100.0 / COUNT(order_id), 1
            ) AS return_rate_pct
        FROM orders
        GROUP BY category
        ORDER BY return_rate_pct DESC
    """,
}

results = {}
for title, sql in queries.items():
    print(f"{'='*55}")
    print(f" {title}")
    print(f"{'='*55}")
    result = pd.read_sql_query(sql, conn)
    results[title] = result
    print(result.to_string(index=False))
    print()

# ── 4. Visualizations ─────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("E-Commerce Sales EDA — Neel Parmar", fontsize=15, fontweight="bold", y=1.01)

colors_cat = ["#2196F3", "#4CAF50", "#FF9800", "#9C27B0", "#F44336"]

# (a) Revenue by Category
ax = axes[0, 0]
cat_df = results["Revenue by Category"]
bars = ax.barh(cat_df["category"], cat_df["revenue"] / 1e6, color=colors_cat)
ax.set_title("Revenue by Category (₹M)", fontweight="bold")
ax.set_xlabel("Revenue (₹ Millions)")
ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f"))
for bar, val in zip(bars, cat_df["revenue"] / 1e6):
    ax.text(val + 0.01, bar.get_y() + bar.get_height()/2,
            f"₹{val:.2f}M", va="center", fontsize=9)
ax.invert_yaxis()

# (b) Order Status Breakdown
ax = axes[0, 1]
status_df = results["Order Status Breakdown"]
pie_colors = ["#4CAF50", "#F44336", "#FF9800", "#2196F3"]
ax.pie(status_df["count"], labels=status_df["status"],
       autopct="%1.1f%%", colors=pie_colors, startangle=140,
       textprops={"fontsize": 10})
ax.set_title("Order Status Breakdown", fontweight="bold")

# (c) Monthly Revenue Trend
ax = axes[1, 0]
trend_df = results["Monthly Revenue Trend"]
trend_df["month_dt"] = pd.to_datetime(trend_df["month"])
ax.plot(trend_df["month_dt"], trend_df["monthly_revenue"] / 1e3,
        color="#2196F3", linewidth=2, marker="o", markersize=4)
ax.fill_between(trend_df["month_dt"], trend_df["monthly_revenue"] / 1e3,
                alpha=0.15, color="#2196F3")
ax.set_title("Monthly Revenue Trend (₹K)", fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (₹ Thousands)")
ax.tick_params(axis="x", rotation=45)

# (d) Return Rate by Category
ax = axes[1, 1]
ret_df = results["Return Rate by Category"]
bar_colors = ["#F44336" if r > 12 else "#FF9800" if r > 10 else "#4CAF50"
              for r in ret_df["return_rate_pct"]]
bars = ax.bar(ret_df["category"], ret_df["return_rate_pct"], color=bar_colors)
ax.set_title("Return Rate by Category (%)", fontweight="bold")
ax.set_ylabel("Return Rate (%)")
ax.tick_params(axis="x", rotation=20)
ax.axhline(ret_df["return_rate_pct"].mean(), color="gray",
           linestyle="--", linewidth=1, label="Avg")
ax.legend(fontsize=9)
for bar, val in zip(bars, ret_df["return_rate_pct"]):
    ax.text(bar.get_x() + bar.get_width()/2, val + 0.1,
            f"{val}%", ha="center", fontsize=9)

plt.tight_layout()
plt.savefig("data/ecommerce_eda_charts.png", dpi=150, bbox_inches="tight")
print("Charts saved to data/ecommerce_eda_charts.png")

conn.close()
print("\nAnalysis complete.")
