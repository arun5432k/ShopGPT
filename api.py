from fastapi import FastAPI
from fastapi import Request
from fastapi.templating import Jinja2Templates

from chatbot import chatbot_search

app = FastAPI()

templates = Jinja2Templates(
    directory="templates"
)


@app.get("/")
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "messages": []
        }
    )


@app.get("/chat")
def chat(
    request: Request,
    q: str
):

    results = chatbot_search(q)

    messages = [

        {
            "role": "user",
            "content": q
        },

        {
            "role": "bot",
            "content":
            f"Found {len(results)} products"
        }

    ]

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={

            "messages": messages,

            "results": results,

            "query": q
        }
    )