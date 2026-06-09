# 🛒 Electronics Store — Sales Data Analysis

A beginner-to-intermediate Python project that demonstrates core data analysis skills using **NumPy** and **Pandas** — no extra visualization libraries required. The project simulates one month of sales data for a small electronics store and extracts meaningful business insights through grouping, filtering, statistical analysis, and pivot tables.

---

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Dataset Description](#dataset-description)
- [Requirements](#requirements)
- [Installation & Usage](#installation--usage)
- [Code Walkthrough](#code-walkthrough)
- [Sample Output](#sample-output)
- [Skills Demonstrated](#skills-demonstrated)
- [Future Improvements](#future-improvements)
- [License](#license)

---

## Project Overview

This project was built to practice and showcase foundational Python data analysis techniques. It generates a synthetic CSV dataset of 200 sales transactions across January 2025 and then analyses that data using only the **NumPy** and **Pandas** libraries. The goal is to answer real business questions (best-selling product, peak revenue days, high-value transactions, etc.) using clean, well-commented code.

---

## Features

- ✅ Automatic dataset generation with a reproducible random seed
- ✅ Basic data exploration (`head`, `info`, `describe`)
- ✅ Revenue and quantity analysis with `groupby` and `sort_values`
- ✅ NumPy statistical computations (mean, median, std, percentiles)
- ✅ Boolean filtering (by product, date, and quantity threshold)
- ✅ Pivot table showing revenue per product per weekday
- ✅ Graceful CSV load/generate logic (`try/except`)
- ✅ Clear, emoji-annotated console output for readability

---

## Project Structure

```
electronics-store-analysis/
│
├── main.py            # Main analysis script
├── sales_data.csv     # Auto-generated dataset (created on first run)
└── README.md          # Project documentation (this file)
```

---

## Dataset Description

The dataset is synthetically generated and contains **200 sales records** covering January 1–31, 2025.

| Column       | Type     | Description                              |
|--------------|----------|------------------------------------------|
| `date`       | datetime | Date of the transaction                  |
| `product`    | string   | Product name                             |
| `category`   | string   | Product category (all "Electronics")     |
| `quantity`   | integer  | Number of units sold (1–5)               |
| `unit_price` | integer  | Price per unit (in local currency)       |
| `total`      | integer  | Total transaction value (`quantity × unit_price`) |

### Products & Prices

| Product     | Unit Price |
|-------------|-----------|
| Keyboard    | 800        |
| Monitor     | 4,000      |
| Mouse       | 400        |
| HDMI cable  | 80         |
| Headphones  | 1,100      |

---

## Requirements

- **Python** 3.8 or higher
- **NumPy** ≥ 1.21
- **Pandas** ≥ 1.3

Install dependencies with:

```bash
pip install numpy pandas
```

---

## Installation & Usage

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/electronics-store-analysis.git
cd electronics-store-analysis
```

### 2. Install dependencies

```bash
pip install numpy pandas
```

### 3. Run the script

```bash
python main.py
```

On the **first run**, the script will generate `sales_data.csv` automatically. On subsequent runs, it will load the existing file.

---

## Code Walkthrough

The script is organized into six clearly separated sections:

### Section 1 — Dataset Generation
The `generate_dataset()` function uses `np.random.seed(42)` for reproducibility, then constructs 200 random records by sampling dates, products, and quantities. The result is saved as `sales_data.csv` via `df.to_csv()`. If the file already exists, it is loaded instead.

### Section 2 — Basic Data Exploration
Uses `df.head()`, `df.info()`, and `df.describe()` to give a quick structural and statistical overview of the loaded DataFrame.

### Section 3 — Sales Analysis (Pandas)
Applies `groupby` and `sum`/`max`/`min` aggregations to answer:
- Which product generated the most revenue?
- Which product sold the most units?
- Which days had the highest total revenue?
- What is the best/worst selling product by quantity?

### Section 4 — NumPy Statistics
Extracts the `total` column as a raw NumPy array and computes: mean, median, standard deviation, min, max, and the 25th/50th/75th percentiles. Also counts transactions above a threshold value (2,000) using boolean array indexing.

### Section 5 — Advanced Filtering
Demonstrates Pandas boolean filtering:
- All sales for a specific product (`Monitor`)
- All sales on a specific date (`2025-01-15`)
- All transactions with `quantity >= 4`

### Section 6 — Pivot Table
Adds a `weekday` column derived from the `date` column, then builds a pivot table showing total revenue broken down by **weekday (rows)** and **product (columns)**. Weekday numbers are replaced with human-readable names for clarity.

---

## Sample Output

```
📂 Loaded existing 'sales_data.csv'

============================================================
🔍 BASIC DATA OVERVIEW
============================================================
First 5 rows:
        date      product    category  quantity  unit_price  total
0 2025-01-15     Keyboard Electronics         3         800   2400
...

============================================================
📊 SALES ANALYSIS
============================================================

💰 Total revenue per product (from highest to lowest):
product
Monitor       156000
Headphones     ...
...

🏆 Best selling product: Mouse (XX units)
⚠️ Worst selling product: HDMI cable (XX units)

============================================================
🧮 NUMPY STATISTICS ON 'total' COLUMN
============================================================
Mean transaction value: XXXX.XX
Median transaction value: XXXX.XX
Standard deviation: XXXX.XX
...
```

*(Exact values depend on the randomly generated dataset.)*

---

## Skills Demonstrated

| Skill | Where Used |
|-------|------------|
| NumPy array operations | Section 4 — stats, percentiles, boolean indexing |
| Pandas DataFrame creation | Section 1 — `pd.DataFrame`, `to_csv` |
| CSV I/O | Section 1 — `pd.read_csv`, `to_csv` |
| `groupby` + aggregation | Section 3 — revenue, quantity per product |
| Boolean filtering | Section 5 — product, date, quantity filters |
| `pivot_table` | Section 6 — weekday × product revenue |
| Date handling | Section 6 — `dt.dayofweek` |
| Error handling | Section 1 — `try/except FileNotFoundError` |
| Code organization | Throughout — docstrings, section headers, comments |

---

## Future Improvements

- Add Matplotlib/Seaborn charts (bar chart, daily revenue trend, heatmap)
- Load real-world sales data from an external CSV or API
- Export the summary report to an Excel file using `openpyxl`
- Add command-line arguments to configure date range or number of records
- Write unit tests for the `generate_dataset()` function using `pytest`

---

## License

This project is released under the [MIT License](https://opensource.org/licenses/MIT). You are free to use, modify, and distribute it for personal or commercial purposes with attribution.
