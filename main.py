# =============================================================================
# Simple Data Analysis Project for an Electronics Store
# Demonstrates basic skills in numpy and pandas (no extra libraries)
# =============================================================================

import numpy as np
import pandas as pd

# -----------------------------------------------------------------------------
# 1. Generate synthetic sales dataset (if not already exists)
# -----------------------------------------------------------------------------
def generate_dataset(filename='sales_data.csv'):
    """Generate a synthetic sales dataset and save as CSV."""
    np.random.seed(42)  # for reproducible results

    # Define date range and product information
    dates = pd.date_range('2025-01-01', '2025-01-31', freq='D')
    products = ['Keyboard', 'Monitor', 'Mouse', 'HDMI cable', 'Headphones']
    # All products belong to 'Electronics' category (could be extended)
    categories = {p: 'Electronics' for p in products}
    prices = {'Keyboard': 800, 'Monitor': 4000, 'Mouse': 400,
              'HDMI cable': 80, 'Headphones': 1100}

    # Generate 200 random sales records
    records = []
    for _ in range(200):
        date = np.random.choice(dates)
        product = np.random.choice(products)
        quantity = np.random.randint(1, 6)          # 1 to 5 units
        unit_price = prices[product]
        total_price = unit_price * quantity
        records.append([date, product, categories[product],
                        quantity, unit_price, total_price])

    # Create DataFrame and save to CSV
    df = pd.DataFrame(records, columns=['date', 'product', 'category',
                                        'quantity', 'unit_price', 'total'])
    df.to_csv(filename, index=False)
    print(f"✅ Dataset generated and saved as '{filename}'")
    return df

# Try to load existing CSV, otherwise generate it
try:
    df = pd.read_csv('sales_data.csv', parse_dates=['date'])
    print("📂 Loaded existing 'sales_data.csv'")
except FileNotFoundError:
    df = generate_dataset()

# -----------------------------------------------------------------------------
# 2. Basic data exploration (pandas)
# -----------------------------------------------------------------------------
print("\n" + "="*60)
print("🔍 BASIC DATA OVERVIEW")
print("="*60)
print("First 5 rows:")
print(df.head())
print("\nDataFrame Info:")
print(df.info())
print("\nBasic statistics (numeric columns):")
print(df.describe())

# -----------------------------------------------------------------------------
# 3. Data analysis using pandas (grouping, filtering, aggregation)
# -----------------------------------------------------------------------------
print("\n" + "="*60)
print("📊 SALES ANALYSIS")
print("="*60)

# Total revenue per product (groupby + sum)
revenue_by_product = df.groupby('product')['total'].sum().sort_values(ascending=False)
print("\n💰 Total revenue per product (from highest to lowest):")
print(revenue_by_product)

# Total quantity sold per product
qty_by_product = df.groupby('product')['quantity'].sum().sort_values(ascending=False)
print("\n📦 Total quantity sold per product:")
print(qty_by_product)

# Daily total revenue
daily_revenue = df.groupby('date')['total'].sum()
print("\n📅 Top 5 days by revenue:")
print(daily_revenue.sort_values(ascending=False).head())

# Average unit price per product (using numpy mean on grouped data)
avg_unit_price = df.groupby('product')['unit_price'].mean()
print("\n💵 Average unit price per product:")
print(avg_unit_price)

# Best selling product (by quantity)
best_product = qty_by_product.idxmax()
best_qty = qty_by_product.max()
print(f"\n🏆 Best selling product: {best_product} ({best_qty} units)")

# Worst selling product
worst_product = qty_by_product.idxmin()
worst_qty = qty_by_product.min()
print(f"⚠️ Worst selling product: {worst_product} ({worst_qty} units)")

# -----------------------------------------------------------------------------
# 4. Using numpy for additional statistics (without pandas helpers)
# -----------------------------------------------------------------------------
print("\n" + "="*60)
print("🧮 NUMPY STATISTICS ON 'total' COLUMN")
print("="*60)

# Extract total column as numpy array
totals = df['total'].values

# Compute basic statistics using numpy
mean_total = np.mean(totals)
median_total = np.median(totals)
std_total = np.std(totals)
min_total = np.min(totals)
max_total = np.max(totals)

print(f"Mean transaction value: {mean_total:.2f}")
print(f"Median transaction value: {median_total:.2f}")
print(f"Standard deviation: {std_total:.2f}")
print(f"Minimum transaction: {min_total}")
print(f"Maximum transaction: {max_total}")

# Percentiles using numpy
percentiles = np.percentile(totals, [25, 50, 75])
print(f"\n25th, 50th, 75th percentiles: {percentiles[0]:.2f}, {percentiles[1]:.2f}, {percentiles[2]:.2f}")

# Count of transactions above a threshold (e.g., 2000)
high_value = totals[totals > 2000]
print(f"\nNumber of transactions above 2000: {len(high_value)}")
print(f"Percentage: {len(high_value)/len(totals)*100:.1f}%")

# -----------------------------------------------------------------------------
# 5. Advanced pandas filtering examples
# -----------------------------------------------------------------------------
print("\n" + "="*60)
print("🔎 FILTERED VIEWS")
print("="*60)

# Sales of a specific product (e.g., 'Monitor')
monitor_sales = df[df['product'] == 'Monitor']
print(f"\n🖥️ Monitor sales: {len(monitor_sales)} transactions")
print(f"   Total revenue from Monitors: {monitor_sales['total'].sum()}")

# Sales on a particular day (e.g., 2025-01-15)
specific_date = '2025-01-15'
sales_on_date = df[df['date'] == specific_date]
if not sales_on_date.empty:
    print(f"\n📆 Sales on {specific_date}:")
    print(sales_on_date[['product', 'quantity', 'total']])
else:
    print(f"\n⚠️ No sales found on {specific_date}")

# High‑quantity sales (quantity >= 4)
high_qty = df[df['quantity'] >= 4]
print(f"\n🔥 Sales with quantity >= 4: {len(high_qty)} transactions")
print(high_qty[['product', 'quantity', 'total']].head())

# -----------------------------------------------------------------------------
# 6. Simple pivot table (pandas alternative to Excel)
# -----------------------------------------------------------------------------
print("\n" + "="*60)
print("📈 PIVOT TABLE: Revenue per product per weekday")
print("="*60)
# Add a weekday column (Monday=0 ... Sunday=6)
df['weekday'] = df['date'].dt.dayofweek
# Create a pivot table: rows = weekday, columns = product, values = total
pivot = df.pivot_table(values='total', index='weekday', columns='product',
                       aggfunc='sum', fill_value=0)
# Rename weekday numbers to names for clarity
weekday_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
pivot.index = weekday_names
print(pivot)

print("\n✅ Analysis completed successfully!")