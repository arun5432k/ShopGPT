import sqlite3




def search_product(filters):


    conn=sqlite3.connect("data/products.db")


    cursor=conn.cursor()



    query="""

    SELECT *

    FROM products

    WHERE 1=1

    """



    values=[]





    if filters["brand"]:


        query += " AND LOWER(brand)=?"


        values.append(filters["brand"])





    if filters["category"]:


        query += " AND LOWER(category)=?"


        values.append(filters["category"])





    if filters["max_price"]:


        query += " AND price <= ?"


        values.append(filters["max_price"])





    if filters["search"]:


        query += """

        AND LOWER(product_name)

        LIKE ?

        """

        values.append(

            "%"+filters["search"]+"%"

        )





    if filters["sort_by"]=="price":


        query += " ORDER BY price ASC"




    elif filters["sort_by"]=="rating":


        query += " ORDER BY rating DESC"




    cursor.execute(query,values)



    results=cursor.fetchall()



    conn.close()



    return results