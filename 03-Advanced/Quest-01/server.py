
import sqlite3
import time
import logging
from collections import deque
from pathlib import Path

from mcp.server import MCPServer
from mcp.types import ToolAnnotations


# Create our MCP server
mcp = MCPServer("Electronics Store")


# Locate project files
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "business.db"
LOG_PATH = BASE_DIR / "server.log"


# Configure logging
logger = logging.getLogger("electronics_store")
logger.setLevel(logging.INFO)
logger.propagate = False

file_handler = logging.FileHandler(
    LOG_PATH,
    encoding="utf-8"
)

file_handler.setLevel(logging.INFO)

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

file_handler.setFormatter(formatter)

logger.addHandler(file_handler)


# Rate limiting configuration
MAX_REQUESTS = 5
TIME_WINDOW = 60

request_timestamps = deque()


# Rate limiting function
def check_rate_limit():
    current_time = time.time()

    while request_timestamps and current_time - request_timestamps[0] >= TIME_WINDOW:
        request_timestamps.popleft()

    if len(request_timestamps) >= MAX_REQUESTS:
        return False

    request_timestamps.append(current_time)
    return True


# Tool 1: Search products
@mcp.tool(
    annotations=ToolAnnotations(
        read_only_hint=True,
        open_world_hint=False
    )
)
def search_products(query: str) -> str:
    """Search electronics store products by name, category, or description."""

    # Input validation
    if not isinstance(query, str):
        logger.warning("Search rejected: query must be text.")
        return "Invalid input. Search query must be text."

    query = query.strip()

    if not query:
        logger.warning("Search rejected: empty query.")
        return "Please provide a search query."

    if len(query) > 100:
        logger.warning("Search rejected: query exceeds 100 characters.")
        return "Search query is too long. Maximum length is 100 characters."

    # Rate limiting
    if not check_rate_limit():
        logger.warning("Search rejected: rate limit exceeded.")
        return "Rate limit exceeded. Please wait before searching again."

    connection = None

    try:
        # Open database in read-only mode
        database_uri = DB_PATH.as_uri() + "?mode=ro"
        connection = sqlite3.connect(database_uri, uri=True)

        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, name, category, price, stock, description
            FROM products
            WHERE name LIKE ?
               OR category LIKE ?
               OR description LIKE ?
            LIMIT 20
        """, (
            f"%{query}%",
            f"%{query}%",
            f"%{query}%"
        ))

        products = cursor.fetchall()

        if not products:
            logger.info("Search completed: no matching products.")
            return f"No products found matching '{query}'."

        results = []

        for product in products:
            results.append(
                f"ID: {product[0]}\n"
                f"Name: {product[1]}\n"
                f"Category: {product[2]}\n"
                f"Price: {product[3]} MAD\n"
                f"Stock: {product[4]}\n"
                f"Description: {product[5]}"
            )

        logger.info("Search completed successfully. Results: %d", len(products))

        return "\n\n".join(results)

    except sqlite3.Error:
        logger.exception("Database error during product search.")
        return "A database error occurred while searching products."

    finally:
        if connection is not None:
            connection.close()


# Start the server
if __name__ == "__main__":
    logger.info("Electronics Store MCP server starting.")
    mcp.run(transport="stdio")
