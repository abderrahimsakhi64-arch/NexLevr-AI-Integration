# Quest 03: API Key Security

## Overview

This project was completed as part of the NEXLEVR AI Integration Beginner Track.

The objective was to understand how API keys should be protected in software projects and how to prevent sensitive credentials from being accidentally exposed through Git.

## Topics Covered

- Understanding API keys and why they are sensitive.
- Storing credentials using `.env` files.
- Protecting secrets with `.gitignore`.
- Using `.env.example` to share configuration templates safely.
- Understanding how to respond when an API key is exposed.
- API key revocation and rotation.

## Practical Implementation

I created a small Git project to demonstrate how sensitive environment files can be excluded from version control.

The implementation included:

1. Creating a `.env` file containing a fake demonstration key.
2. Configuring `.gitignore` to exclude `.env` files.
3. Creating `.env.example` with placeholder values.
4. Initializing a local Git repository.
5. Staging and committing only `.gitignore` and `.env.example`.
6. Verifying that `.env` remained ignored by Git.

## Tools and Technologies

- **Git:** Version control system.
- **Command Prompt:** Executing Git commands.
- **Notepad:** Creating and editing configuration files.
- **Windows 10
