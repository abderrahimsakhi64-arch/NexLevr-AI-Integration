
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import * as z from 'zod/v4';
import fs from 'node:fs/promises';
import path from 'node:path';

// Create the MCP server
const server = new McpServer({
  name: 'atlas-electronics-assistant',
  version: '1.0.0'
});

// File locations
const dataDirectory = path.join(process.cwd(), 'data');
const productsPath = path.join(dataDirectory, 'products.json');
const inventoryPath = path.join(dataDirectory, 'inventory.csv');

// Tool 1: Look up a product
server.registerTool(
  'lookup_product',
  {
    description: 'Search the Atlas Electronics product catalogue by product name.',
    inputSchema: {
      product_name: z.string().min(1).describe(
        'The name or part of the product name to search for'
      )
    }
  },
  async ({ product_name }) => {
    try {
      const fileContent = await fs.readFile(productsPath, 'utf-8');
      const products = JSON.parse(fileContent);

      const searchTerm = product_name.trim().toLowerCase();

      const matches = products.filter(product =>
        product.name.toLowerCase().includes(searchTerm)
      );

      if (matches.length === 0) {
        return {
          content: [
            {
              type: 'text',
              text: `No products found matching "${product_name}".`
            }
          ]
        };
      }

      const formattedResults = matches.map(product => ({
        ...product,
        price: `${product.price} MAD`
      }));

      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify(formattedResults, null, 2)
          }
        ]
      };

    } catch (error) {
      return {
        isError: true,
        content: [
          {
            type: 'text',
            text: `Product search failed: ${error.message}`
          }
        ]
      };
    }
  }
);

// Tool 2: Check product stock
server.registerTool(
  'check_stock',
  {
    description: 'Check the available stock quantity and warehouse of an Atlas Electronics product.',
    inputSchema: {
      product: z.string().min(1).describe(
        'The product name or product ID to check'
      )
    }
  },
  async ({ product }) => {
    try {
      const fileContent = await fs.readFile(inventoryPath, 'utf-8');

      const rows = fileContent
        .trim()
        .split(/\r?\n/)
        .slice(1);

      const searchTerm = product.trim().toLowerCase();

      const matches = rows
        .map(row => {
          const [product_id, product_name, quantity, warehouse] =
            row.split(',');

          return {
            product_id,
            product_name,
            quantity: Number(quantity),
            warehouse
          };
        })
        .filter(item =>
          item.product_id.toLowerCase() === searchTerm ||
          item.product_name.toLowerCase().includes(searchTerm)
        );

      if (matches.length === 0) {
        return {
          content: [
            {
              type: 'text',
              text: `No inventory record found for "${product}".`
            }
          ]
        };
      }

      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify(
              matches.map(item => ({
                ...item,
                availability: item.quantity > 0 ? 'In stock' : 'Out of stock'
              })),
              null,
              2
            )
          }
        ]
      };

    } catch (error) {
      return {
        isError: true,
        content: [
          {
            type: 'text',
            text: `Stock check failed: ${error.message}`
          }
        ]
      };
    }
  }
);


// Tool 3: Manage to-do tasks
server.registerTool(
  'manage_todo',
  {
    description: 'Add, list, or complete tasks for Atlas Electronics.',
    inputSchema: {
      action: z.enum(['add', 'list', 'complete']).describe(
        'Choose whether to add, list, or complete a task'
      ),
      task: z.string().min(1).optional().describe(
        'The task description. Required when adding a task'
      ),
      task_id: z.number().int().positive().optional().describe(
        'The ID of the task. Required when completing a task'
      )
    }
  },
  async ({ action, task, task_id }) => {
    try {
      const fileContent = await fs.readFile(
        path.join(dataDirectory, 'todos.json'),
        'utf-8'
      );

      const todos = JSON.parse(fileContent);

      if (action === 'add') {
        if (!task || !task.trim()) {
          throw new Error('Please provide a task description.');
        }

        const newTodo = {
          id: todos.length > 0
            ? Math.max(...todos.map(todo => todo.id)) + 1
            : 1,
          task: task.trim(),
          completed: false
        };

        todos.push(newTodo);

        await fs.writeFile(
          path.join(dataDirectory, 'todos.json'),
          JSON.stringify(todos, null, 2)
        );

        return {
          content: [{
            type: 'text',
            text: `Task created successfully:\n${JSON.stringify(newTodo, null, 2)}`
          }]
        };
      }

      if (action === 'list') {
        return {
          content: [{
            type: 'text',
            text: todos.length > 0
              ? JSON.stringify(todos, null, 2)
              : 'No tasks found.'
          }]
        };
      }

      if (action === 'complete') {
        if (!task_id) {
          throw new Error('Please provide the task ID to complete.');
        }

        const todo = todos.find(item => item.id === task_id);

        if (!todo) {
          throw new Error(`Task with ID ${task_id} was not found.`);
        }

        todo.completed = true;

        await fs.writeFile(
          path.join(dataDirectory, 'todos.json'),
          JSON.stringify(todos, null, 2)
        );

        return {
          content: [{
            type: 'text',
            text: `Task marked as completed:\n${JSON.stringify(todo, null, 2)}`
          }]
        };
      }

    } catch (error) {
      return {
        isError: true,
        content: [{
          type: 'text',
          text: `To-do operation failed: ${error.message}`
        }]
      };
    }
  }
);


// Start the MCP server
await serveStdio(() => server);
