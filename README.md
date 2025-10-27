# Ask-Twitter:  



**Ask-Twitter** scrapes your personal X timeline, analyzes it with AI, and lets you chat with your feed to surface noise.

---

##  Features

-  **Scrapes your personal X feed** (the `/home` timeline — not public profiles or hashtags(maybe we can do that too))
-  **Saves ~100 latest tweets** as clean, structured JSON
-  **Chat with your feed**:
  - *"Is this feed just noise or informative?"*
  - *"What's trending in AI today?"*
  - *"Did my favorite person tweet today?"*

---

##  Quick Start

### Prerequisites
- Python 3.8+
- A Twitter/X account
- [uv](https://github.com/astral-sh/uv) (or use `pip`)
- **Either**: Gemini API key **or** Ollama installed locally

### Installation
```bash
# Clone the repo
git clone https://github.com/yourusername/ask-twitter.git
cd ask-twitter

# Create virtual environment
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
uv pip install playwright google-generativeai
playwright install chromium
```

---

## Usage Guide

### Step 1: Export Your X Cookies

1. Install the [Get cookies.txt LOCALLY](https://addons.mozilla.org/en-US/firefox/addon/get-cookies-txt-locally/) browser extension
2. Log in to [X/Twitter](https://x.com) in your browser
3. Click the extension icon and export cookies
4. Save the file as `x.com_cookies.txt` in this repo's root folder

### Step 2: Convert Cookies to Playwright Format
```bash
uv run convert_cookies.py
```

This creates `twitter_state.json` (used by Playwright to authenticate).

### Step 3: Scrape Your Feed
```bash
uv run get_feed.py
```

Your feed is now saved as `feed.json` (~100 latest tweets).

### Step 4: Chat With Your Feed

**Option A: Using Gemini API (cloud)**
```bash
# edit your key in .env (see .env.example) 
uv run chat_api.py
```

**Option B: Using Ollama (local)**
```bash
# Make sure Ollama is running with a model installed
# Example: ollama run llama2
uv run chat.py
```

Then ask questions like:
- *"Summarize today's most important tweets"*
- *"Which tweets are about AI research?"*
- *"Show me the funniest posts"*

---



---

## ⚠️ Important Notes

### Privacy & Security
- **Never commit** `x.com_cookies.txt` or `twitter_state.json` — they grant full access to your account
- Add these to `.gitignore`:
```
  x.com_cookies.txt
  twitter_state.json
  feed.json
  .env
  __pycache__/
```
- Cloud LLM APIs (Gemini/OpenAI) will send your tweet data to their servers
- Use Ollama if you want fully local processing

### Terms of Service
- This tool automates browser interactions with X/Twitter
- While it uses your legitimate login credentials, automated scraping may violate [X's Terms of Service](https://twitter.com/en/tos)
- Use responsibly and at your own risk
- Consider X's official API for production use cases

### Limitations
- Scrapes only the latest ~100 tweets (configurable in code)
- Requires keeping cookies fresh (re-export if login expires)
- Rate limits may apply if scraping too frequently

---


##  License

MIT License - feel free to use and modify!

---


