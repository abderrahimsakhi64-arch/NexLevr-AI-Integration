import json
from urllib.request import urlopen
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

# Functions that retrieve data from our FastAPI service
def get_products():
    with urlopen("http://127.0.0.1:8000/products") as response:
        return json.loads(response.read().decode("utf-8"))


def get_product(product_id):
    url = f"http://127.0.0.1:8000/products/{product_id}"

    with urlopen(url) as response:
        return json.loads(response.read().decode("utf-8"))


# Tell Gemini which functions are available
tools = [
    {
        "type": "function",
        "name": "get_products",
        "description": "Retrieve all products from the Atlas Electronics inventory.",
        "parameters": {
            "type": "object",
            "properties": {}
        }
    },
    {
        "type": "function",
        "name": "get_product",
        "description": "Retrieve one product using its product ID.",
        "parameters": {
            "type": "object",
            "properties": {
                "product_id": {
                    "type": "string",
                    "description": "The product ID, for example P001."
                }
            },
            "required": ["product_id"]
        }
    }
]

# Connect function names to Python functions
available_functions = {
    "get_products": get_products,
    "get_product": get_product
}

# Customer question
user_input = "Do you have any Relay Module 5V available?"

previous_id = None

# Function-calling conversation
while True:
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=user_input,
        tools=tools,
        previous_interaction_id=previous_id
    )

    function_results = []

    for step in interaction.steps:
        if step.type == "function_call":
            result = available_functions[step.name](**step.arguments)

            print(f"Function called: {step.name}")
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
        break

    user_input = function_results
    previous_id = interaction.id

print("\nGemini's final answer:")
print(interaction.output_text)