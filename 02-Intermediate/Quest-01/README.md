
# Atlas Electronics Business Assistant

A custom MCP (Model Context Protocol) server built with Node.js that helps a small electronics business manage its product catalogue, check inventory, and organize tasks.

## Project Overview

This project was developed as part of the NEXLEVR AI Integration Internship, Intermediate Track, Quest 01: Build Your Own MCP Server.

The server provides three tools that allow an AI assistant, such as Claude Desktop, to interact with local business data.

## Available Tools

### 1. lookup_product

Searches the Atlas Electronics product catalogue by product name.

- **Input:** Product name or part of a product name.
- **Data source:** `data/products.json`
- **Output:** Product ID, name, category, and price in MAD.

### 2. check_stock

Checks the available stock quantity and warehouse location of a product.

- **Input:** Product name or product ID.
- **Data source:** `data/inventory.csv`
- **Output:** Product details, quantity, warehouse, and availability status.

### 3. manage_todo

Manages business tasks.

- **Add:** Creates a new task.
- **List:** Displays all saved tasks.
- **Complete:** Marks a task as completed.
- **Data source:** `data/todos.json`

## Technologies Used

- Node.js
- JavaScript
- Model Context Protocol (MCP)
- Official MCP TypeScript SDK
- Zod
- Claude Desktop
- JSON and CSV

## Project Structure

```text
Quest-01/
├── data/
│   ├── products.json
│   ├── inventory.csv
│   └── todos.json
├── src/
│   └── index.js
├── .gitignore
├── package.json
├── package-lock.json
└── README.md
```

## Installation

### Requirements

- Node.js
- npm
- Claude Desktop

### Setup

1. Clone this repository:

   ```bash
   git clone https://github.com/abderrahimsakhi64-arch/nexlever-ai-integration.git
   ```

2. Navigate to the project folder:

   ```bash
   cd nexlever-ai-integration/02-Intermediate/Quest-01
   ```

3. Install the dependencies:

   ```bash
   npm install
   ```

4. Start the MCP server:

   ```bash
   npm run start
   ```

## Claude Desktop Configuration

Add the following server configuration inside the `mcpServers` object in your Claude Desktop configuration file.

Replace the Windows path if your project is stored somewhere else.

```json
{
  "atlas-electronics-assistant": {
    "command": "cmd",
    "args": [
      "/c",
      "cd /d C:\\Users\\Hp\\Documents\\nexlever-ai-integration\\02-Intermediate\\Quest-01 && npm run start"
    ]
  }
}
```

Restart Claude Desktop after saving the configuration.

## Testing

The following operations were tested successfully using Claude Desktop:

| Tool | Test | Result |
|---|---|---|
| lookup_product | Search for Arduino and ESP32 | Passed |
| check_stock | Check P004 and ESP32 stock | Passed |
| manage_todo | Add a task | Passed |
| manage_todo | List saved tasks | Passed |
| manage_todo | Complete a task | Passed |

The to-do functionality was also verified by checking the saved data in `todos.json`.

## Security and File Management

- `.gitignore` excludes `node_modules/` and `.env`.
- Business data is stored locally in JSON and CSV files.
- Dependencies can be restored using `npm install`.

## Learning Outcomes

Through this project, I gained practical experience in:

- Building a custom MCP server.
- Creating and registering MCP tools.
- Defining tool inputs using Zod.
- Reading and writing local JSON and CSV files.
- Connecting an MCP server to Claude Desktop.
- Testing tool execution and data persistence.

## Author

Developed by Abderrahim Sakhi

As part of the NEXLEVR AI Integration Internship.
