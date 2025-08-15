#!/usr/bin/env python3
import sqlite3

conn = sqlite3.connect("sales_data.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS sales")
cur.execute(
    """
    CREATE TABLE sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sale_date TEXT NOT NULL,
        product TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        price REAL NOT NULL
    )
    """
)

rows = [
    ("2025-08-01", "Laptop",      2, 55000.00),
    ("2025-08-02", "Laptop",      1, 56000.00),
    ("2025-08-03", "Phone",       5, 18000.00),
    ("2025-08-03", "Phone",       3, 17500.00),
    ("2025-08-04", "Headphones", 10,  2200.00),
    ("2025-08-04", "Headphones",  4,  2000.00),
    ("2025-08-05", "Keyboard",    7,  1500.00),
    ("2025-08-05", "Mouse",      12,   700.00),
    ("2025-08-06", "Laptop",      1, 54000.00),
    ("2025-08-06", "Phone",       2, 19000.00),
    ("2025-08-07", "Keyboard",    3,  1600.00),
    ("2025-08-07", "Mouse",       8,   650.00),
    ("2025-08-08", "Headphones",  6,  2100.00),
    ("2025-08-08", "Phone",       4, 18500.00),
    ("2025-08-09", "Laptop",      1, 57000.00),
]

cur.executemany(
    "INSERT INTO sales (sale_date, product, quantity, price) VALUES (?,?,?,?)",
    rows
)

conn.commit()
conn.close()
print("Created sales_data.db with", len(rows), "rows.")
