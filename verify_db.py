import sqlite3

conn = sqlite3.connect("data/products.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM products")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()