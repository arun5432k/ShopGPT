import sqlite3
import csv


connection = sqlite3.connect("data/products.db")

cursor = connection.cursor()



def clean_rating(value):

    if value == "" or value is None:
        return 0.0

    return float(value)



with open("data/Products.csv", "r", encoding="utf-8") as file:


    csv_reader = csv.DictReader(file)


    for row in csv_reader:


        cursor.execute(

            """

            INSERT INTO products

            (

            product_id,

            product_name,

            product_description,

            category,

            brand,

            price,

            rating,

            stock_quantity

            )


            VALUES (?, ?, ?, ?, ?, ?, ?, ?)

            """,

            (

            row["product_id"],

            row["product_name"],

            row["product_description"],

            row["category"],

            row["brand"],

            float(row["price "]),

            clean_rating(row["rating"]),

            int(row["stock_quantity"])

            )

        )



connection.commit()

connection.close()


print("Products Imported Successfully")