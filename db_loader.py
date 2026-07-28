import sqlite3


def get_all_products():

    conn = sqlite3.connect("data/products.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM products"
    )

    rows = cursor.fetchall()

    conn.close()

    return rows