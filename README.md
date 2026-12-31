Note: AI tools, including ChatGPT, were used to assist with the development of the code, debugging, optimization, and preparation of this documentation. The project design, implementation, and testing were carried out by me.

# Browser Automation Agent

An AI-powered browser automation project built with **Python, Browser Use, and Google Gemini API**.

This project allows an AI agent to interact with a web browser, understand web pages, perform searches, navigate between pages, and execute multi-step browser tasks using natural language instructions.

## Features

- Automated browser navigation.
- Google Gemini API integration.
- Natural language task execution.
- YouTube search and video discovery.
- Opening multiple browser tabs.
- DOM-based browser interaction to reduce visual token consumption.
- API usage and request tracking.
- Environment variable support for API key security.

## Technologies Used

- Python
- Browser Use
- Google Gemini API
- Playwright
- python-dotenv

## Project Structure

```text
browser-agent/
│
├── browser_agent.py
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd browser-agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install browser dependencies

```bash
playwright install chromium
```

### 4. Configure your API key

Create a `.env` file in the project directory.

Add your Google Gemini API key:

```env
GOOGLE_API_KEY=YOUR_API_KEY_HERE
```

You can obtain an API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Never share your `.env` file or upload your API key to GitHub.**

### 5. Run the project

```bash
python browser_agent.py
```

## How It Works

The project uses Browser Use to translate natural language instructions into browser actions.

Google Gemini acts as the reasoning engine, deciding what actions the browser agent should perform.

For example, you can instruct the agent to:

- Search YouTube for a specific chess match.
- Find relevant videos.
- Compare video view counts.
- Open selected videos in separate tabs.
- Close unnecessary browser tabs.

Tasks can be customized directly in the `task` parameter inside `browser_agent.py`.

## Reducing API Token Consumption

Browser automation can generate a significant number of Gemini API requests.

To reduce token consumption:

- Use `use_vision=False` when visual analysis is unnecessary.
- Keep task instructions clear and concise.
- Avoid unnecessary browser interactions.
- Use Python and Playwright for repetitive actions instead of asking the AI to perform every individual step.
- Set `use_vision=False` when visual page analysis is not required. This allows the agent to rely on DOM-based interaction instead of processing screenshots, helping reduce unnecessary visual token consumption.

**Development tip:** You can use ChatGPT to plan tasks, write Python code, debug errors, and optimize automation workflows before sending instructions to Gemini. This helps avoid unnecessary Gemini API requests and saves your API quota.

## API Usage and Token Tracking

At the end of each execution, the script reports available usage statistics, including:

- Input tokens
- Output tokens
- Total token usage
- Number of API requests
- Execution steps

These statistics help you monitor how many tokens the agent consumes while completing a task.

You can also monitor your API usage, request limits, and quota information directly through **Google AI Studio**:

- [Google AI Studio – Usage](https://aistudio.google.com/usage)
- [Google AI Studio – Rate Limits](https://aistudio.google.com/rate-limit)

**Note:** Token statistics printed by the script may differ slightly from the official usage and billing data displayed in Google AI Studio.

## Customizing Tasks with ChatGPT

You don't need to understand every part of the code to customize the agent.

If you want the agent to perform a different task, I recommend using **ChatGPT** to:

1. Explain what you want the browser agent to do.
2. Ask ChatGPT to convert your instructions into an optimized Browser Use task.
3. Ask it to modify the Python code according to your requirements.
4. Get help debugging errors and improving performance.
5. Copy the revised code into `browser_agent.py` and run it.

**My recommendation:** Before running a new task, discuss it with ChatGPT and refine your instructions and code. This can reduce unnecessary Gemini API requests, save tokens, and make the automation more efficient.

You can use ChatGPT as your coding assistant and Gemini as the AI engine that executes browser tasks.

Actual usage and quota information can also be checked through [Google