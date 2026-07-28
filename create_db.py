import sqlite3


connection = sqlite3.connect("data/products.db")

cursor = connection.cursor()


cursor.execute("""

CREATE TABLE IF NOT EXISTS products (

    product_id TEXT PRIMARY KEY,

    product_name TEXT,

    product_description TEXT,

    category TEXT,

    brand TEXT,

    price REAL,

    rating REAL,

    stock_quantity INTEGER

)

""")


connection.commit()

connection.close()


print("Database Created Successfully")