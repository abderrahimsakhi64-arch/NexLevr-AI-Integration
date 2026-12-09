
import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

MODEL = "gemini-3.5-flash-lite"

DATA_FILE = Path(__file__).parent / "data" / "products.json"


def get_products():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def get_product(product_id):
    products = get_products()

    for product in products:
        if product["id"] == product_id:
            return product

    return {"error": "Product not found"}


tools = [
    {
        "type": "function",
        "name": "get_products",
        "description": "Retrieve all products, prices, and stock levels.",
        "parameters": {
            "type": "object",
            "properties": {}
        }
    },
    {
        "type": "function",
        "name": "get_product",
        "description": "Retrieve one product using its ID.",
        "parameters": {
            "type": "object",
            "properties": {
                "product_id": {
                    "type": "string",
                    "description": "Product ID, for example P001."
                }
            },
            "required": ["product_id"]
        }
    }
]

available_functions = {
    "get_products": get_products,
    "get_product": get_product
}


def ask_gemini(question):
    interaction = client.interactions.create(
        model=MODEL,
        input=question,
        tools=tools
    )

    for attempt in range(5):
        function_results = []

        for step in interaction.steps:
            if step.type == "function_call":
                print(f"Calling function: {step.name}")

                function = available_functions[step.name]
                result = function(**step.arguments)

                print(f"Function result: {result}")

                function_results.append({
                    "type": "function_result",
                    "name": step.name,
                    "call_id": step.id,
                    "result": [
                        {
                            "type": "text",
                            "text": json.dumps(result)
                        }
                    ]
                })

        if not function_results:
            return interaction.output_text

        interaction = client.interactions.create(
            model=MODEL,
            input=function_results,
            tools=tools,
            previous_interaction_id=interaction.id
        )

    raise RuntimeError("Maximum function-calling steps exceeded.")
