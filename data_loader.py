import json

def load_products():

    with open("data/products.json", "r") as file:
        products = json.load(file)

    return products