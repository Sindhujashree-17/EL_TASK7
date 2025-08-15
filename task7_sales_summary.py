#!/usr/bin/env python3
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1) Connect to SQLite DB
conn = sqlite3.connect("sales_data.db")

# 2) Basic sales summary query
query = """
SELECT
    product,
    SUM(quantity) AS total_qty,
    ROUND(SUM(quantity * price), 2) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;
"""

# 3) Load into pandas
df = pd.read_sql_query(query, conn)

# 4) Print results
print("Basic Sales Summary by Product:")
print(df.to_string(index=False))

# 5) Plot a simple bar chart of Revenue by Product
ax = df.plot(kind='bar', x='product', y='revenue', legend=False, title='Revenue by Product')
ax.set_xlabel('Product')
ax.set_ylabel('Revenue')
plt.tight_layout()
plt.savefig("sales_chart.png", dpi=150)
plt.close()

conn.close()
print("Saved bar chart -> sales_chart.png")
