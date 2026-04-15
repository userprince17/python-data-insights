# ============================================
# MARKETING DATA ANALYSIS & VISUALIZATION
# ============================================
# This script analyzes Google Ads data and creates clear visualizations
# with profit/loss analysis in Indian Rupees

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 6)
plt.rcParams['font.size'] = 10

# ============================================
# STEP 1: LOAD AND CLEAN THE DATA
# ============================================

print("=" * 60)
print("LOADING AND CLEANING DATA")
print("=" * 60)

# Read the CSV file
df = pd.read_csv('GoogleAds_DataAnalytics_Sales_Uncleaned.csv')

print(f"Original data shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}\n")

# Function to clean currency columns (remove ₹, $, ?, commas, spaces)
def clean_currency(value):
    if pd.isna(value) or value == '':
        return np.nan
    value = str(value).replace('₹', '').replace('$', '').replace('?', '').replace(',', '').strip()
    try:
        return float(value)
    except:
        return np.nan

# Clean the data
df['Spend'] = df[' Spend '].apply(clean_currency)  # Note the space in ' Spend '
df['Revenue'] = df['Revenue'].apply(clean_currency)

# Fix Device column - standardize to lowercase
df['Device'] = df['Device'].str.lower().str.strip()

# Handle missing values
print("Handling missing values...")
df['Conversion Rate'] = pd.to_numeric(df['Conversion Rate'], errors='coerce')
df['Leads'] = pd.to_numeric(df['Leads'], errors='coerce')
df['Conversions'] = pd.to_numeric(df['Conversions'], errors='coerce')

# Fill missing conversion rates with the average
df['Conversion Rate'].fillna(df['Conversion Rate'].mean(), inplace=True)

# Drop rows where Revenue or Spend is missing
df = df.dropna(subset=['Revenue', 'Spend'])

# Convert Revenue to Indian Rupee (assuming $ to ₹ conversion at 1:83)
USD_TO_INR = 83
df['Revenue_INR'] = df['Revenue'] * USD_TO_INR
df['Spend_INR'] = df['Spend']  # Already in INR format based on data

# Calculate Profit/Loss
df['Profit_Loss_INR'] = df['Revenue_INR'] - df['Spend_INR']

# Create Profit Status column
df['Status'] = df['Profit_Loss_INR'].apply(lambda x: 'Profit' if x > 0 else 'Loss')

print(f"Cleaned data shape: {df.shape}")
print("\nData Sample (first 5 rows):")
print(df[['Campaign_Name', 'Device', 'Spend_INR', 'Revenue_INR', 'Profit_Loss_INR', 'Status']].head())
print("\nBasic Statistics:")
print(f"Total Revenue: ₹{df['Revenue_INR'].sum():,.2f}")
print(f"Total Spend: ₹{df['Spend_INR'].sum():,.2f}")
print(f"Total Profit/Loss: ₹{df['Profit_Loss_INR'].sum():,.2f}")
print(f"Number of Profitable Campaigns: {(df['Profit_Loss_INR'] > 0).sum()}")
print(f"Number of Loss Campaigns: {(df['Profit_Loss_INR'] <= 0).sum()}")

# ============================================
# STEP 2: VISUALIZATIONS
# ============================================

print("\n" + "=" * 60)
print("CREATING VISUALIZATIONS")
print("=" * 60)

# Color scheme: Green for Profit, Red for Loss
color_map = {'Profit': '#2ecc71', 'Loss': '#e74c3c'}

# ------ CHART 1: Revenue vs Spend Trend ------
print("\n1. Creating Revenue vs Spend Trend Line Chart...")
fig, ax = plt.subplots(figsize=(14, 6))

# Create a cumulative view by ad index
df_sorted = df.sort_values('Ad_Date', errors='coerce')
x_range = range(len(df_sorted))

ax.plot(x_range, df_sorted['Revenue_INR'].values, marker='o', 
        linewidth=2.5, label='Revenue (₹)', color='#3498db', markersize=4)
ax.plot(x_range, df_sorted['Spend_INR'].values, marker='s', 
        linewidth=2.5, label='Spend (₹)', color='#e74c3c', markersize=4)

ax.fill_between(x_range, df_sorted['Spend_INR'].values, 
                df_sorted['Revenue_INR'].values, 
                where=(df_sorted['Revenue_INR'].values >= df_sorted['Spend_INR'].values),
                alpha=0.2, color='#2ecc71', label='Profit Area')

ax.set_xlabel('Advertisement Timeline', fontsize=11, fontweight='bold')
ax.set_ylabel('Amount (₹)', fontsize=11, fontweight='bold')
ax.set_title('Revenue vs Spend Over Time', fontsize=13, fontweight='bold', pad=20)
ax.legend(loc='upper left', fontsize=10)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('01_Revenue_vs_Spend_Trend.png', dpi=300, bbox_inches='tight')
plt.show()

# ------ CHART 2: Profit/Loss by Campaign ------
print("2. Creating Profit/Loss by Campaign Bar Chart...")
campaign_profit = df.groupby('Campaign_Name')['Profit_Loss_INR'].sum().sort_values()

fig, ax = plt.subplots(figsize=(12, 6))
colors = [color_map['Profit'] if x > 0 else color_map['Loss'] for x in campaign_profit.values]

bars = ax.barh(range(len(campaign_profit)), campaign_profit.values, color=colors)
ax.set_yticks(range(len(campaign_profit)))
ax.set_yticklabels(campaign_profit.index, fontsize=10)
ax.set_xlabel('Profit / Loss (₹)', fontsize=11, fontweight='bold')
ax.set_title('Profit/Loss by Campaign', fontsize=13, fontweight='bold', pad=20)
ax.axvline(x=0, color='black', linestyle='-', linewidth=0.8)

# Add value labels on bars
for i, (bar, value) in enumerate(zip(bars, campaign_profit.values)):
    ax.text(value, i, f' ₹{value:,.0f}', va='center', 
            ha='left' if value > 0 else 'right', fontsize=9, fontweight='bold')

ax.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('02_Profit_Loss_by_Campaign.png', dpi=300, bbox_inches='tight')
plt.show()

# ------ CHART 3: Performance by Device ------
print("3. Creating Device Performance Bar Chart...")
device_stats = df.groupby('Device').agg({
    'Revenue_INR': 'sum',
    'Spend_INR': 'sum'
}).reset_index()

device_stats['Profit_Loss'] = device_stats['Revenue_INR'] - device_stats['Spend_INR']

fig, ax = plt.subplots(figsize=(10, 6))
x = np.arange(len(device_stats))
width = 0.25

bars1 = ax.bar(x - width, device_stats['Revenue_INR'], width, 
               label='Revenue', color='#3498db', alpha=0.8)
bars2 = ax.bar(x, device_stats['Spend_INR'], width, 
               label='Spend', color='#e74c3c', alpha=0.8)
bars3 = ax.bar(x + width, device_stats['Profit_Loss'], width, 
               label='Profit/Loss', color=['#2ecc71' if x > 0 else '#e74c3c' 
                                          for x in device_stats['Profit_Loss']], alpha=0.8)

ax.set_xlabel('Device Type', fontsize=11, fontweight='bold')
ax.set_ylabel('Amount (₹)', fontsize=11, fontweight='bold')
ax.set_title('Device Performance - Revenue vs Spend', fontsize=13, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(device_stats['Device'].str.capitalize(), fontsize=10)
ax.legend(fontsize=10)
ax.grid(True, alpha=0.3, axis='y')

# Add value labels
for bars in [bars1, bars2, bars3]:
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'₹{height:,.0f}', ha='center', va='bottom', fontsize=8)

plt.tight_layout()
plt.savefig('03_Device_Performance.png', dpi=300, bbox_inches='tight')
plt.show()

# ------ CHART 4: Profit Distribution (Pie Chart) ------
print("4. Creating Profit Distribution by Device Pie Chart...")
fig, ax = plt.subplots(figsize=(10, 7))

device_profit = df.groupby('Device')['Profit_Loss_INR'].sum()
colors_pie = ['#2ecc71' if x > 0 else '#e74c3c' for x in device_profit.values]

wedges, texts, autotexts = ax.pie(device_profit.values, 
                                    labels=device_profit.index.str.capitalize(),
                                    autopct='%1.1f%%',
                                    colors=colors_pie,
                                    startangle=90,
                                    textprops={'fontsize': 10, 'fontweight': 'bold'})

ax.set_title('Profit/Loss Distribution by Device', fontsize=13, fontweight='bold', pad=20)

# Add legend with values
legend_labels = [f"{device.capitalize()}: ₹{value:,.0f}" 
                 for device, value in device_profit.items()]
ax.legend(legend_labels, loc='upper left', bbox_to_anchor=(0.85, 1), fontsize=9)

plt.tight_layout()
plt.savefig('04_Profit_Distribution_Pie.png', dpi=300, bbox_inches='tight')
plt.show()

# ------ CHART 5: Clicks vs Conversions Scatter Plot ------
print("5. Creating Clicks vs Conversions Scatter Plot...")
fig, ax = plt.subplots(figsize=(12, 7))

scatter = ax.scatter(df['Clicks'], df['Conversions'], 
                     c=df['Profit_Loss_INR'], cmap='RdYlGn',
                     s=100, alpha=0.6, edgecolors='black', linewidth=0.5)

ax.set_xlabel('Number of Clicks', fontsize=11, fontweight='bold')
ax.set_ylabel('Number of Conversions', fontsize=11, fontweight='bold')
ax.set_title('Clicks vs Conversions (colored by Profit/Loss)', fontsize=13, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3)

cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Profit/Loss (₹)', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig('05_Clicks_vs_Conversions.png', dpi=300, bbox_inches='tight')
plt.show()

# ------ CHART 6: ROI by Device ------
print("6. Creating ROI (Return on Investment) by Device...")
df['ROI'] = ((df['Revenue_INR'] - df['Spend_INR']) / df['Spend_INR']) * 100

roi_by_device = df.groupby('Device')['ROI'].mean().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10, 6))
colors_roi = ['#2ecc71' if x > 0 else '#e74c3c' for x in roi_by_device.values]

bars = ax.bar(roi_by_device.index.str.capitalize(), roi_by_device.values, 
              color=colors_roi, alpha=0.8, edgecolor='black', linewidth=1.5)

ax.set_ylabel('Average ROI (%)', fontsize=11, fontweight='bold')
ax.set_xlabel('Device Type', fontsize=11, fontweight='bold')
ax.set_title('Average ROI by Device', fontsize=13, fontweight='bold', pad=20)
ax.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
ax.grid(True, alpha=0.3, axis='y')

# Add value labels
for bar, value in zip(bars, roi_by_device.values):
    ax.text(bar.get_x() + bar.get_width()/2, value,
            f'{value:.1f}%', ha='center', va='bottom' if value > 0 else 'top',
            fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig('06_ROI_by_Device.png', dpi=300, bbox_inches='tight')
plt.show()

# ------ CHART 7: Conversion Rate Analysis ------
print("7. Creating Conversion Rate Analysis...")
fig, ax = plt.subplots(figsize=(12, 6))

device_conv = df.groupby('Device')['Conversion Rate'].mean().sort_values(ascending=False)

bars = ax.barh(device_conv.index.str.capitalize(), device_conv.values * 100, 
               color='#9b59b6', alpha=0.8, edgecolor='black', linewidth=1.5)

ax.set_xlabel('Average Conversion Rate (%)', fontsize=11, fontweight='bold')
ax.set_title('Conversion Rate by Device', fontsize=13, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3, axis='x')

# Add value labels
for bar, value in zip(bars, device_conv.values):
    ax.text(value, bar.get_y() + bar.get_height()/2,
            f' {value*100:.2f}%', ha='left', va='center',
            fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig('07_Conversion_Rate_Analysis.png', dpi=300, bbox_inches='tight')
plt.show()

# ------ CHART 8: Campaign Spending Distribution ------
print("8. Creating Campaign Spending Distribution...")
campaign_spend = df.groupby('Campaign_Name')['Spend_INR'].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.bar(range(len(campaign_spend)), campaign_spend.values, 
              color='#e67e22', alpha=0.8, edgecolor='black', linewidth=1.5)

ax.set_xticks(range(len(campaign_spend)))
ax.set_xticklabels(campaign_spend.index, rotation=45, ha='right', fontsize=10)
ax.set_ylabel('Total Spend (₹)', fontsize=11, fontweight='bold')
ax.set_title('Campaign Spending Distribution', fontsize=13, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3, axis='y')

# Add value labels
for bar, value in zip(bars, campaign_spend.values):
    ax.text(bar.get_x() + bar.get_width()/2, value,
            f'₹{value:,.0f}', ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.savefig('08_Campaign_Spending.png', dpi=300, bbox_inches='tight')
plt.show()

# ============================================
# STEP 3: DETAILED SUMMARY REPORT
# ============================================

print("\n" + "=" * 60)
print("DETAILED SUMMARY REPORT")
print("=" * 60)

print("\n📊 OVERALL METRICS:")
print(f"  Total Advertisements: {len(df)}")
print(f"  Total Revenue: ₹{df['Revenue_INR'].sum():,.2f}")
print(f"  Total Spend: ₹{df['Spend_INR'].sum():,.2f}")
print(f"  Total Profit: ₹{df[df['Profit_Loss_INR'] > 0]['Profit_Loss_INR'].sum():,.2f}")
print(f"  Total Loss: ₹{df[df['Profit_Loss_INR'] < 0]['Profit_Loss_INR'].sum():,.2f}")
print(f"  Net Profit/Loss: ₹{df['Profit_Loss_INR'].sum():,.2f}")
print(f"  Average ROI: {df['ROI'].mean():.2f}%")

print("\n📱 DEVICE PERFORMANCE:")
for device in df['Device'].unique():
    device_data = df[df['Device'] == device]
    profit = device_data['Profit_Loss_INR'].sum()
    roi = device_data['ROI'].mean()
    print(f"\n  {device.upper()}:")
    print(f"    Revenue: ₹{device_data['Revenue_INR'].sum():,.2f}")
    print(f"    Spend: ₹{device_data['Spend_INR'].sum():,.2f}")
    print(f"    Profit/Loss: ₹{profit:,.2f} ({'✓ PROFIT' if profit > 0 else '✗ LOSS'})")
    print(f"    ROI: {roi:.2f}%")

print("\n🎯 CAMPAIGN PERFORMANCE:")
for campaign in df['Campaign_Name'].unique():
    campaign_data = df[df['Campaign_Name'] == campaign]
    profit = campaign_data['Profit_Loss_INR'].sum()
    roi = campaign_data['ROI'].mean()
    print(f"\n  {campaign}:")
    print(f"    Ads: {len(campaign_data)}")
    print(f"    Revenue: ₹{campaign_data['Revenue_INR'].sum():,.2f}")
    print(f"    Spend: ₹{campaign_data['Spend_INR'].sum():,.2f}")
    print(f"    Profit/Loss: ₹{profit:,.2f} ({'✓ PROFIT' if profit > 0 else '✗ LOSS'})")
    print(f"    Avg ROI: {roi:.2f}%")

print("\n" + "=" * 60)
print("✅ ANALYSIS COMPLETE!")
print("=" * 60)
print("\n📁 Charts saved as PNG files:")
print("   - 01_Revenue_vs_Spend_Trend.png")
print("   - 02_Profit_Loss_by_Campaign.png")
print("   - 03_Device_Performance.png")
print("   - 04_Profit_Distribution_Pie.png")
print("   - 05_Clicks_vs_Conversions.png")
print("   - 06_ROI_by_Device.png")
print("   - 07_Conversion_Rate_Analysis.png")
print("   - 08_Campaign_Spending.png")
print("\n🎨 Color Scheme Used:")
print("   🟢 Green (#2ecc71) = Profit")
print("   🔴 Red (#e74c3c) = Loss/Spend")
print("\n💱 All amounts shown in Indian Rupees (₹)")
