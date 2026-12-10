
# Quest 01: Reliable MCP Server for a Business

## Project Overview

This project implements a read-only Model Context Protocol (MCP) server for a fictional electronics store.

The server connects to a SQLite product database and allows MCP clients to search for products by name, category, or description.

## Features

- **MCP Server:** Exposes business data through the Model Context Protocol.
- **Product Search:** Searches the electronics store database.
- **Read-Only Access:** Prevents the server from modifying the database.
- **Input Validation:** Rejects empty queries and queries exceeding 100 characters.
- **Rate Limiting:** Allows a maximum of 5 searches per 60 seconds.
- **Logging:** Records successful searches, warnings, and database errors.
- **SQL Parameterization:** Uses parameterized SQL queries to help prevent SQL injection.

## Technologies Used

- Python
- SQLite
- Model Context Protocol (MCP)
- MCP Python SDK

## Project Structure

```text
Quest 01/
│
├── server.py
├── init_db.py
├── test_server.py
├── business.db
├── requirements.txt
├── CODE_REVIEW.md
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/abderrahimsakhi64-arch/nexlever-ai-integration.git
```

### 2. Navigate to the project folder

```bash
cd nexlever-ai-integration/03-Advanced/Quest 01
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows CMD:

```cmd
venv\Scripts\activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Database Initialization

To create or initialize the SQLite database, run:

```bash
python init_db.py
```

The database contains five sample electronics products.

## Running the Tests

Run the MCP client test script:

```bash
python test_server.py
```

The tests cover:

- Valid product searches.
- Empty search queries.
- Whitespace-only queries.
- Queries exceeding the character limit.
- Searches for products that do not exist.

Rate limiting was also tested separately using repeated requests.

## MCP Tool

### `search_products`

Searches the product database using a text query.

**Input:**
- `query` (string): Product name, category, or description.

**Example:**

```json
{
  "query": "Arduino"
}
```

The tool returns matching product information, including:

- Product ID
- Name
- Category
- Price
- Stock
- Description

## Security Measures

- SQLite database connections use read-only mode.
- Input validation rejects invalid queries.
- SQL queries use parameterized inputs.
- Rate limiting restricts repeated requests.
- Logging records relevant server activity.

## Documentation

See [CODE_REVIEW.md](CODE_REVIEW.md) for the code review, identified limitations, and recommended improvements.

## Project Status

Developed as part of the NEXLEVR AI Integration Internship, Advanced Track, Quest 01.
