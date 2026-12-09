import json
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

from ai_service import ask_gemini

app = FastAPI()

# Load product data
DATA_FILE = Path(__file__).parent / "data" / "products.json"

with open(DATA_FILE, "r", encoding="utf-8") as file:
    products = json.load(file)


@app.get("/")
async def root():
    return {"message": "Atlas Electronics API is running!"}


@app.get("/products")
async def get_products():
    return products


@app.get("/products/{product_id}")
async def get_product(product_id: str):
    for product in products:
        if product["id"] == product_id:
            return product

    return {"error": "Product not found"}


# Customer question structure
class CustomerQuestion(BaseModel):
    question: str


# AI customer assistant
@app.post("/ask")
async def ask_question(data: CustomerQuestion):
    answer = ask_gemini(data.question)

    return {"answer": answer}