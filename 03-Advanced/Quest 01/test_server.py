
import asyncio

from mcp import Client
from server import mcp


async def main():
    async with Client(mcp) as client:

        test_queries = [
            ("Valid query", "Arduino"),
            ("Empty query", ""),
            ("Whitespace query", "   "),
            ("Long query", "A" * 101),
            ("Unknown product", "Gaming Laptop XYZ")
        ]

        for test_name, query in test_queries:
            print(f"\nTEST: {test_name}")
            print("-" * 40)

            result = await client.call_tool(
                "search_products",
                {"query": query}
            )

            for item in result.content:
                if hasattr(item, "text"):
                    print(item.text)


if __name__ == "__main__":
    asyncio.run(main())
