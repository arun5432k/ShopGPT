import sqlite3

def search_by_brand(brand):
    
    conn = sqlite3.connect("data/products.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        
        SELECT * 
        FROM products
        WHERE brand = ?
        """,
        (brand,)

    )
        
    results = cursor.fetchall()

    conn.close()

    return results