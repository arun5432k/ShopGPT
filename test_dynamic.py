from parser import parse_query
from dynamic_search import search_products

query = input("Enter Query:")

filters = parse_query(query)

results = search_products(filters)

print("\nResults:\n")

for product in results:
    print(product)
