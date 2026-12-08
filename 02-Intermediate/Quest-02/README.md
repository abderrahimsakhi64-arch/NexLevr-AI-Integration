# Quest 02: Content Automation Bot

## Overview

**Blog-to-Social Content Automation** is an n8n workflow that monitors an RSS feed, uses AI to generate three different social media captions from new articles, and sends them to a Telegram chat for review.

The project demonstrates how RSS feeds, AI language models, and messaging platforms can work together to automate content creation.

## Workflow Architecture

```text
RSS Feed Trigger
       |
       v
Edit Fields
       |
       v
Basic LLM Chain <--- OpenAI Chat Model
       |
       v
Telegram Send Message
```

## Technologies Used

- **n8n:** Workflow automation platform
- **BBC Technology RSS Feed:** Source of blog articles
- **OpenAI GPT-5 mini:** Generates social media captions
- **Telegram Bot API:** Delivers captions for review

## How It Works

1. **Monitor RSS Feed:** The workflow checks the BBC Technology RSS feed every 5 minutes.
2. **Extract Article Data:** The Edit Fields node extracts the article title, link, and description.
3. **Generate Captions:** OpenAI generates exactly three caption styles:
   - Professional and informative
   - Conversational and engaging
   - Short and catchy
4. **Send to Telegram:** The generated captions are sent to a Telegram chat for manual review before publishing.

## Workflow Demonstration

Watch the video demonstration of the complete automation process:

[▶ Watch the Content Automation Bot Demo](screenshots/workflow-demo.mp4)

## Project Structure

```text
Quest-02/
├── workflow/
│   └── blog-to-social-automation.json
├── screenshots/
│   ├── workflow-overview.png
│   ├── telegram-result.png
│   └── workflow-demo.mp4
└── README.md
```

## Setup Instructions

### Requirements

- An n8n account
- An OpenAI API account and API key
- A Telegram account
- A Telegram bot created using BotFather

### Installation

1. Download the workflow JSON file from the `workflow` folder.
2. Open your n8n workspace.
3. Import the workflow JSON.
4. Configure your OpenAI credentials in the OpenAI Chat Model node.
5. Configure your Telegram bot credentials in the Telegram node.
6. Replace the Telegram Chat ID placeholder with your own numeric chat ID.
7. Test the workflow.
8. Activate the workflow to enable automatic execution.

**Important:** The published JSON is a sanitized template. It does not contain private API keys, bot tokens, or personal chat identifiers.

## Testing

The workflow was tested to verify that:

- The RSS feed returns article data.
- Article information is correctly extracted.
- The AI generates three different captions.
- The Telegram bot successfully delivers the generated captions.
- The workflow runs automatically.

## Security Considerations

- API keys and bot tokens must be stored in n8n credentials.
- Never publish private credentials or personal chat IDs.
- The GitHub workflow file uses placeholders for private configuration.

## Learning Outcomes

Through this project, I gained practical experience with:

- Building automated workflows using n8n.
- Working with RSS feeds.
- Connecting AI language models to automation workflows.
- Creating structured AI prompts.
- Integrating Telegram bots.
- Testing and troubleshooting automated processes.
