# 🛒 E-Commerce Sales EDA — SQL + Python

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![SQLite](https://img.shields.io/badge/SQLite-3-lightgrey)
![Pandas](https://img.shields.io/badge/Pandas-2.0-green)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7-orange)

Exploratory Data Analysis of 2,000 e-commerce orders using **SQL queries on SQLite** and Python visualizations. This project demonstrates end-to-end data analysis — from raw data ingestion to actionable business insights.

---

## 📊 Key Insights

| Metric | Value |
|---|---|
| Total Delivered Orders | ~1,400 |
| Top Revenue Category | Electronics |
| Highest Return Rate | Home & Kitchen |
| Best Performing Region | West |
| Preferred Payment | Credit Card / UPI |

---

## 🔍 SQL Queries Covered

- **Revenue aggregation** — total, average order value, by category and region
- **Time-series analysis** — monthly revenue trend over 24 months
- **Status breakdown** — delivery, return, cancellation rates
- **HAVING clause** — filtering high-value category-payment combinations
- **Conditional aggregation** — return rate calculation using `CASE WHEN`
- **Window-style percentage** — order share per status as % of total

---

## 📁 Project Structure

```
sql_ecommerce_eda/
│
├── analysis.py                  # Main script — SQL queries + charts
├── data/
│   ├── ecommerce_orders.csv     # Generated dataset (2,000 rows)
│   ├── ecommerce.db             # SQLite database
│   └── ecommerce_eda_charts.png # Output visualizations
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

```bash
# Clone the repo
git clone https://github.com/Neelparmar13/sql-ecommerce-eda.git
cd sql-ecommerce-eda

# Install dependencies
pip install -r requirements.txt

# Run the analysis
python analysis.py
```

---

## 📈 Visualizations

The script generates a 4-panel dashboard:
1. **Revenue by Category** — horizontal bar chart
2. **Order Status Breakdown** — pie chart
3. **Monthly Revenue Trend** — line chart with fill
4. **Return Rate by Category** — bar chart with average benchmark line

---

## 🛠 Tech Stack

| Tool | Usage |
|---|---|
| Python 3.9+ | Core language |
| SQLite3 | In-memory relational database |
| Pandas | Data manipulation + SQL result handling |
| Matplotlib | Visualizations |
| NumPy | Synthetic data generation |

---

## 👤 Author

**Neel Parmar**
📧 neelparmar950@gmail.com
🔗 [LinkedIn](https://linkedin.com/in/neelparmar13) · [GitHub](https://github.com/Neelparmar13)
