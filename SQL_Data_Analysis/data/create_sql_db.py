import pandas as pd
import sqlite3

# Load sales CSV from Sales project
df = pd.read_csv('../Sales_Performance_Dashboard/data/sales_data.csv')

# Create SQLite database
conn = sqlite3.connect('data/sales.db')
df.to_sql('Sales', conn, if_exists='replace', index=False)
conn.close()

print("SQLite database 'sales.db' created successfully!")
import pandas as pd
import sqlite3

# Load sales CSV from Sales project
df = pd.read_csv('../Sales_Performance_Dashboard/data/sales_data.csv')

# Create SQLite database
conn = sqlite3.connect('data/sales.db')
df.to_sql('Sales', conn, if_exists='replace', index=False)
conn.close()

print("SQLite database 'sales.db' created successfully!")
