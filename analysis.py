import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Load dataset
df = pd.read_csv(r'C:\Users\swarn\Desktop\Suppy Chain Risk Analysis\DataCoSupplyChainDataset.csv', encoding='latin-1')

print("Dataset loaded successfully!")
print(f"Shape: {df.shape}")

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# --- CHART 1: Monthly Sales Trend ---
df['Order_Date'] = pd.to_datetime(df['order date (DateOrders)'], format='%m/%d/%Y %H:%M')
df['order_month'] = df['Order_Date'].dt.to_period('M')
monthly_sales = df.groupby('order_month')['Sales'].sum().reset_index()
monthly_sales['order_month'] = monthly_sales['order_month'].astype(str)

plt.figure(figsize=(14, 6))
plt.plot(monthly_sales['order_month'], monthly_sales['Sales'], marker='o', color='steelblue', linewidth=2)
plt.xticks(rotation=45, ha='right', fontsize=8)
plt.title('Monthly Sales Trend (2015-2018)', fontsize=14, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Total Sales ($)')
plt.tight_layout()
plt.savefig('chart1_monthly_sales.png', dpi=150)
plt.show()
print("Chart 1 saved!")

# --- CHART 2: Late Delivery Risk by Shipping Mode ---
shipping_risk = df.groupby('Shipping Mode')['Late_delivery_risk'].mean().reset_index()
shipping_risk['late_risk_pct'] = shipping_risk['Late_delivery_risk'] * 100
shipping_risk = shipping_risk.sort_values('late_risk_pct', ascending=False)

plt.figure(figsize=(8, 5))
bars = plt.bar(shipping_risk['Shipping Mode'], shipping_risk['late_risk_pct'], color=['#d32f2f','#f57c00','#fbc02d','#388e3c'])
plt.title('Late Delivery Risk by Shipping Mode', fontsize=14, fontweight='bold')
plt.xlabel('Shipping Mode')
plt.ylabel('Late Delivery Risk (%)')
for bar, val in zip(bars, shipping_risk['late_risk_pct']):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, f'{val:.1f}%', ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('chart2_shipping_risk.png', dpi=150)
plt.show()
print("Chart 2 saved!")

# --- CHART 3: Sales vs Profit Scatter ---
sample = df.sample(n=5000, random_state=42)
plt.figure(figsize=(8, 6))
plt.scatter(sample['Sales'], sample['Order Profit Per Order'], alpha=0.3, color='steelblue', s=10)
plt.title('Sales vs Profit Correlation', fontsize=14, fontweight='bold')
plt.xlabel('Sales ($)')
plt.ylabel('Profit Per Order ($)')
plt.tight_layout()
plt.savefig('chart3_sales_profit.png', dpi=150)
plt.show()
print("Chart 3 saved!")

# --- CHART 4: Customer Segment Profit ---
seg_profit = df.groupby('Customer Segment')['Order Profit Per Order'].sum().reset_index()
seg_profit = seg_profit.sort_values('Order Profit Per Order', ascending=False)

plt.figure(figsize=(7, 5))
plt.bar(seg_profit['Customer Segment'], seg_profit['Order Profit Per Order'], color=['#1565c0','#42a5f5','#90caf9'])
plt.title('Total Profit by Customer Segment', fontsize=14, fontweight='bold')
plt.xlabel('Customer Segment')
plt.ylabel('Total Profit ($)')
plt.tight_layout()
plt.savefig('chart4_segment_profit.png', dpi=150)
plt.show()
print("Chart 4 saved!")

print("\nAll 4 charts saved successfully!")