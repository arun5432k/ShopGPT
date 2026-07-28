import sqlite3



def get_brands():


    conn=sqlite3.connect("data/products.db")

    cursor=conn.cursor()


    cursor.execute(
        "SELECT DISTINCT LOWER(brand) FROM products"
    )


    brands=[row[0] for row in cursor.fetchall()]


    conn.close()


    return brands






def get_categories():


    conn=sqlite3.connect("data/products.db")

    cursor=conn.cursor()


    cursor.execute(
        "SELECT DISTINCT LOWER(category) FROM products"
    )


    categories=[row[0] for row in cursor.fetchall()]


    conn.close()


    return categories





def parse_query(user_input):


    text=user_input.lower()



    filters={


        "brand":None,

        "category":None,

        "search":None,

        "max_price":None,

        "min_rating":None,

        "sort_by":None,

        "sort_order":None,

        "recommend":False

    }




    for brand in get_brands():

        if brand in text:

            filters["brand"]=brand

            break




    for category in get_categories():

        if category in text:

            filters["category"]=category

            break




    words=text.split()



    for key in ["under","below"]:


        if key in words:


            index=words.index(key)


            if index+1 < len(words):

                try:

                    filters["max_price"]=float(words[index+1])

                except:

                    pass





    if "cheapest" in text:


        filters["sort_by"]="price"

        filters["sort_order"]="asc"




    if "highest rated" in text:


        filters["sort_by"]="rating"

        filters["sort_order"]="desc"





    if any(word in text for word in [

        "recommend",

        "best",

        "suggest"

    ]):

        filters["recommend"]=True





    if not filters["brand"] and not filters["category"]:

        filters["search"]=text




    return filters