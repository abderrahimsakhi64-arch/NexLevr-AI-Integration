# Intermediate Quest 03: Connect an AI to Business Data

## Overview

This project connects a Gemini AI assistant to a business product database through a FastAPI service.

The assistant can answer customer questions about product information, prices, and stock availability using real business data stored in a JSON file.

## Project Architecture

```text
Customer
   |
   v
FastAPI POST /ask
   |
   v
Gemini AI
   |
   v
Function Calling
   |
   v
Business Data Functions
   |
   v
products.json
   |
   v
Customer Answer
```

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Google Gemini API
- Google GenAI SDK
- JSON
- Python-dotenv

## Project Structure

```text
Quest-03/
├── data/
│   └── products.json
├── screenshots/
│   └── ai-product-response.png
├── .env.example
├── .gitignore
├── ai_service.py
├── main.py
└── requirements.txt
```

## How It Works

1. Product information is stored in `data/products.json`.
2. FastAPI exposes endpoints to retrieve product information.
3. A customer submits a question through `POST /ask`.
4. Gemini analyzes the question and decides which function to call.
5. Python executes the requested function to retrieve business data.
6. Gemini uses the retrieved information to generate a customer-friendly answer.

## Available AI Functions

| Function | Description |
|---|---|
| `get_products()` | Retrieves all products |
| `get_product(product_id)` | Retrieves a product by ID |

## Setup Instructions

### Requirements

- Python 3.10 or newer
- A Google Gemini API key

### Installation

1. Clone the repository.
2. Navigate to the Quest-03 folder.
3. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file using `.env.example` as a template and add your own Gemini API key.

6. Start the FastAPI server:

```bash
uvicorn main:app --reload
```

7. Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## Testing

Test the `POST /ask` endpoint with this example:

```json
{
  "question": "Do you have any Relay Module 5V available? What is its price?"
}
```

Expected business information:

- Product: Relay Module 5V
- Product ID: P004
- Price: 30 MAD
- Stock: 0
- Availability: Out of stock

## Demonstration

See the `screenshots/ai-product-response.png` file for the successful API response.

## Security

- API keys are stored in `.env`.
- `.env` is excluded from Git using `.gitignore`.
- `.env.example` provides a placeholder for other developers.
- The virtual environment is excluded from version control.

## Learning Outcomes

- Building REST APIs with FastAPI.
- Reading business data from JSON.
- Integrating Gemini with Python.
- Understanding AI function calling.
- Connecting an AI assistant to structured business data.
- Protecting API credentials using environment variables.