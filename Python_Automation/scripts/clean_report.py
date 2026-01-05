import pandas as pd

# Load dataset
df = pd.read_csv('../data/sales_data.csv')

# Data cleaning
df['Date'] = pd.to_datetime(df['Date'])
df['Revenue'] = df['Revenue'].fillna(0)

# Summary statistics
summary = df.groupby('Product').agg({
    'Units_Sold': 'sum',
    'Revenue': 'sum'
}).reset_index()

# Save report
summary.to_csv('../data/sales_summary.csv', index=False)
print("Report saved as sales_summary.csv")
