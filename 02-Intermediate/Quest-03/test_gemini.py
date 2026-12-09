from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

response = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Introduce yourself in one short sentence."
)

print("Gemini response:")
print(response.output_text)