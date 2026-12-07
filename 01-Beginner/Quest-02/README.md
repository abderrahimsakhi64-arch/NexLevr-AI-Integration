# Quest 02: Using an MCP Server

## Overview

This project was completed as part of the NEXLEVR AI Integration Beginner Track.

The objective was to understand the Model Context Protocol (MCP) and demonstrate how an AI assistant can interact with local files through an MCP server.

## Project: Business Data Analysis Using MCP

I configured the Filesystem MCP server with Claude Desktop to access and analyze business documents stored in a specific local folder.

## Tools and Technologies

- **Claude Desktop:** AI assistant used to interact with the MCP server.
- **Model Context Protocol (MCP):** Protocol connecting the AI assistant to external tools and resources.
- **Filesystem MCP Server:** Provides controlled access to local files.
- **Node.js and npx:** Used to run the MCP server.

## Implementation

The project involved:

1. Configuring the Filesystem MCP server in Claude Desktop.
2. Restricting access to a specific business data folder.
3. Applying read-only permissions.
4. Allowing Claude to list and read business documents.
5. Using the retrieved information to generate a business analysis.

## Security and Permissions

The server was configured with read-only access to the authorized folder.

Claude could read and analyze the files but could not create, modify, or delete them.

Tool access required user approval.

## Key Learnings

- Understanding the purpose of MCP.
- Connecting an AI assistant to external tools.
- Configuring an MCP server.
- Managing file access and permissions.
- Applying the principle of least privilege.
- Understanding how AI assistants use external resources.

## Project Status

**Completed**

Part of the NEXLEVR AI Integration Beginner Track.

## Demonstration

A practical demonstration of the MCP integration is available here:

[Watch the MCP Server Demonstration](https://lnkd.in/p/edEUvnZK)

The video demonstrates Claude Desktop interacting with the Filesystem MCP server to access and analyze the authorized business documents.
