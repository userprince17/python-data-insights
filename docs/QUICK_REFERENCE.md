# 🚀 Quick Reference Guide

## Installation (Copy-Paste Ready)

### Step 1: Install Libraries
```bash
pip install pandas numpy matplotlib seaborn openpyxl --upgrade
```

### Step 2: Run the Code
```bash
# For Python script
python Marketing_Analysis_Complete.py

# For Jupyter
# Open .ipynb file and run cells
```

---

## 📊 Understanding the Visualizations

### Chart Type Guide

#### 1️⃣ LINE GRAPH (Revenue vs Spend)
```
Purpose: Show trends over time
When to use: Track revenue and spending patterns
What it shows: Two lines (revenue & spend) with profit area in green
```

#### 2️⃣ HORIZONTAL BAR (Profit/Loss)
```
Purpose: Compare campaigns at a glance
When to use: Identify best/worst performing campaigns
What it shows: Green bars (profit), red bars (loss)
```

#### 3️⃣ GROUPED BAR (Device Performance)
```
Purpose: Compare multiple metrics by device
When to use: Device optimization decisions
What it shows: 3 bars per device (Revenue, Spend, Profit)
```

#### 4️⃣ PIE CHART (Profit Distribution)
```
Purpose: Show proportions of profit by device
When to use: Understand market segment contribution
What it shows: Slices with percentages and values
```

#### 5️⃣ SCATTER PLOT (Clicks vs Conversions)
```
Purpose: Find relationships between variables
When to use: Analyze conversion efficiency
What it shows: Points colored by profit/loss
```

#### 6️⃣ BAR CHART (ROI)
```
Purpose: Compare return on investment
When to use: Decide where to invest more budget
What it shows: Percentage return for each device
```

---

## 🎨 Color Reference

| Use Case | Color | Hex Code |
|----------|-------|----------|
| Profit | Green | #2ecc71 |
| Loss/Spend | Red | #e74c3c |
| Revenue | Blue | #3498db |
| Conversion | Purple | #9b59b6 |
| Neutral | Orange | #e67e22 |

---

## 💰 Currency Conversion

### Current Setup
```python
USD_TO_INR = 83
# 1 Dollar = 83 Rupees
```

### To Change Exchange Rate
```python
# Find this line:
USD_TO_INR = 83

# Change to your desired rate:
USD_TO_INR = 88  # If USD to INR is 1:88
```

### Example Conversions
```
$100 → ₹8,300 (at 1:83 rate)
$1,000 → ₹83,000
$10,000 → ₹830,000
```

---

## 📈 Interpreting Key Metrics

### ROI Interpretation
```
ROI = (Revenue - Spend) / Spend × 100%

Examples:
- 50% ROI  = Earn 50 paise for every rupee spent
- 100% ROI = Earn 1 rupee for every rupee spent
- 200% ROI = Earn 2 rupees for every rupee spent

What's Good?
- 50%+ = Good
- 100%+ = Excellent
- Negative = Loss
```

### Conversion Rate
```
Conversion Rate = (Conversions / Clicks) × 100%

Examples:
- 2% = 1 conversion per 50 clicks
- 5% = 1 conversion per 20 clicks
- 10% = 1 conversion per 10 clicks

What's Good? (Industry average: 2-5%)
- Below 2% = Room for improvement
- 2-5% = Average
- Above 5% = Excellent
```

### CTR (Click-Through Rate)
```
CTR = (Clicks / Impressions) × 100%

Example:
- 4,000 impressions
- 100 clicks
- CTR = (100/4000) × 100 = 2.5%
```

---

## 🔧 Customization Code Snippets

### Change Chart Figure Size
```python
# Find this line:
plt.rcParams['figure.figsize'] = (14, 6)

# Change to:
plt.rcParams['figure.figsize'] = (16, 8)  # Larger
plt.rcParams['figure.figsize'] = (12, 5)  # Smaller
```

### Change Chart Style
```python
# Current:
sns.set_style("whitegrid")

# Other options:
sns.set_style("darkgrid")   # Dark background
sns.set_style("dark")       # Very dark
sns.set_style("white")      # Clean white
sns.set_style("ticks")      # With ticks
```

### Change Chart Colors
```python
# Find these lines:
color_profit = '#2ecc71'   # Green
color_loss = '#e74c3c'     # Red
color_revenue = '#3498db'  # Blue

# Change to your preferred colors:
color_profit = '#1abc9c'    # Turquoise
color_loss = '#e74c3c'      # Keep red
color_revenue = '#f39c12'   # Orange
```

### Add Title Styling
```python
# Current:
ax.set_title('Chart Title', fontsize=13, fontweight='bold')

# More options:
ax.set_title('Chart Title', 
             fontsize=14,           # Font size
             fontweight='bold',     # bold, normal, light
             color='#2c3e50',       # Text color
             pad=20)                # Space from chart
```

### Change Bar Colors Gradient
```python
# Current (solid colors):
colors = ['#2ecc71' if x > 0 else '#e74c3c' for x in data]

# Using colormaps:
colors = plt.cm.RdYlGn(np.linspace(0, 1, len(data)))
bars = ax.bar(x, y, color=colors)
```

---

## 📝 Data Cleaning Details

### What Happens to Your Data?

**Before Cleaning:**
```
Spend: "₹ 500.50", "? 300", "1000"
Device: "DESKTOP", "desktop", "Desktop", "MOBILE"
Revenue: "$1,234.56", "₹ 5000"
```

**After Cleaning:**
```
Spend: 500.5, 300.0, 1000.0
Device: "desktop", "desktop", "desktop", "mobile"
Revenue: 102,548.48, 415,000.0 (converted to INR)
```

### Missing Value Handling
```python
# Conversion Rate: Fills missing values with AVERAGE
df['Conversion Rate'].fillna(df['Conversion Rate'].mean())

# Revenue/Spend: Removes entire ROW if missing
df = df.dropna(subset=['Revenue', 'Spend'])

# Leads: Fills with 0 (if added)
df['Leads'].fillna(0, inplace=True)
```

---

## 📊 DataFrame Operations Guide

### View Data
```python
# First 5 rows
print(df.head())

# Last 5 rows
print(df.tail())

# Random 10 rows
print(df.sample(10))

# Data info
print(df.info())

# Statistics
print(df.describe())
```

### Filter Data
```python
# Profitable campaigns only
profitable = df[df['Profit_Loss_INR'] > 0]

# Desktop device only
desktop = df[df['Device'] == 'desktop']

# High ROI (>50%)
high_roi = df[df['ROI'] > 50]

# Multiple conditions
filtered = df[(df['Device'] == 'mobile') & (df['ROI'] > 100)]
```

### Group & Aggregate
```python
# Sum by device
by_device = df.groupby('Device')['Revenue_INR'].sum()

# Multiple aggregations
summary = df.groupby('Device').agg({
    'Revenue_INR': 'sum',
    'Spend_INR': 'sum',
    'ROI': 'mean',
    'Conversions': 'sum'
})

# Sort results
summary.sort_values('Revenue_INR', ascending=False)
```

---

## 🐛 Debugging Tips

### Check for Missing Values
```python
print(df.isnull().sum())
# Shows count of missing values per column
```

### Check Data Types
```python
print(df.dtypes)
# Verify columns are correct type (float, int, object)
```

### View Unique Values
```python
print(df['Device'].unique())
# Check all device types: ['desktop', 'mobile', 'tablet']
```

### Check for Duplicates
```python
print(df.duplicates().sum())
# Count of duplicate rows
```

### Calculate Statistics
```python
# Min, max, mean for a column
print(f"Min: {df['ROI'].min():.2f}%")
print(f"Max: {df['ROI'].max():.2f}%")
print(f"Mean: {df['ROI'].mean():.2f}%")
```

---

## 💡 Code Snippets You Can Copy

### Calculate Total Profit
```python
total_profit = df['Profit_Loss_INR'].sum()
print(f"Total Profit: ₹{total_profit:,.2f}")
```

### Find Best Campaign
```python
best_campaign = df.groupby('Campaign_Name')['ROI'].mean().idxmax()
print(f"Best Campaign: {best_campaign}")
```

### Find Best Device
```python
best_device = df.groupby('Device')['ROI'].mean().idxmax()
print(f"Best Device: {best_device.upper()}")
```

### Calculate Profit Percentage
```python
profit_percent = (df['Profit_Loss_INR'].sum() / df['Revenue_INR'].sum()) * 100
print(f"Profit Margin: {profit_percent:.2f}%")
```

### Count Profitable vs Loss
```python
profitable_count = (df['Profit_Loss_INR'] > 0).sum()
loss_count = (df['Profit_Loss_INR'] <= 0).sum()
print(f"Profitable: {profitable_count}, Loss: {loss_count}")
```

---

## 🎯 Common Use Cases

### Use Case 1: Quick Device Performance Check
```python
# Run this to get device summary in console
device_summary = df.groupby('Device').agg({
    'Revenue_INR': ['sum', 'mean'],
    'Spend_INR': ['sum', 'mean'],
    'ROI': 'mean'
})
print(device_summary)
```

### Use Case 2: Campaign Comparison
```python
# Compare all campaigns
campaign_summary = df.groupby('Campaign_Name')['Profit_Loss_INR'].sum().sort_values(ascending=False)
print(campaign_summary)
```

### Use Case 3: Find Top Performers
```python
# Top 5 most profitable ads
top_ads = df.nlargest(5, 'Profit_Loss_INR')[['Campaign_Name', 'Device', 'Profit_Loss_INR', 'ROI']]
print(top_ads)
```

### Use Case 4: Find Problem Areas
```python
# Ads with negative ROI (losses)
losing_ads = df[df['ROI'] < 0][['Campaign_Name', 'Device', 'Profit_Loss_INR', 'ROI']]
print(losing_ads)
```

---

## 📌 Important Notes

### Note 1: Always Run Installation First
```bash
pip install seaborn openpyxl
```

### Note 2: CSV File Must Be in Same Directory
```
Your Project Folder/
├── Marketing_Analysis_Complete.py
├── GoogleAds_DataAnalytics_Sales_Uncleaned.csv  ← MUST BE HERE
└── output/
    └── [Generated PNG files]
```

### Note 3: Exchange Rate is Configurable
Current rate: 1 USD = ₹83
Change this if needed for accuracy

### Note 4: Charts are Saved Automatically
```
01_Revenue_vs_Spend_Trend.png
02_Profit_Loss_by_Campaign.png
... etc
```

---

## 🆘 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| "No module named pandas" | `pip install pandas` |
| "No module named seaborn" | `pip install seaborn` |
| "File not found" | Check CSV filename and location |
| "ValueError: could not convert" | Data cleaning handles this automatically |
| "Charts look ugly" | Increase figure size: `plt.rcParams['figure.figsize'] = (16, 8)` |

---

## 🎓 Learning Path

1. **Understand the code** → Read README.md
2. **Run the code** → Execute in Jupyter or Python
3. **View the charts** → Check generated PNG files
4. **Read the output** → Understand console statistics
5. **Customize colors** → Change hex codes in code
6. **Modify metrics** → Calculate additional KPIs
7. **Automate reporting** → Schedule regular runs

---

## 📞 Support Resources

- **Data types issue?** → Check `df.info()` and `df.dtypes`
- **Value errors?** → The code handles these automatically
- **Chart quality?** → Adjust figure size and DPI
- **Need more charts?** → Copy-paste existing chart code and modify
- **Want different colors?** → Use hex color codes in color variables

---

**Start your analysis now! 🚀**

All the code is ready to use. Just:
1. Install libraries
2. Place CSV file
3. Run the script
4. Enjoy your professional visualizations!
