from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from chatbot import chatbot_search


app = FastAPI()



app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)



class SearchRequest(BaseModel):

    query: str





@app.get("/")
def home():

    return {

        "message":"ShopGPT API Running"

    }





@app.post("/search")
def search_products(request: SearchRequest):


    results = chatbot_search(request.query)



    products=[]



    for product in results:


        products.append({

            "product_id":product[0],

            "name":product[1],

            "description":product[2],

            "category":product[3],

            "brand":product[4],

            "price":product[5],

            "rating":product[6],

            "stock":product[7]

        })



    return {

        "results":products

    }