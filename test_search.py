from sql_search import search_by_brand

results = search_by_brand("Nike")

for products in results:

    print(products)

    