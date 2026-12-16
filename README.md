# Roadmap: Python + n8n Automation Projects

A collection of **small automation projects** I built while learning **Python** and **n8n**. Each one solves a real problem: **tracking prices**, **watching Reddit**, **sending a daily briefing**, and **logging the weather**.

---

## What's in this repo

```
roadmap/
├── n8n/                 # n8n workflows (import the .json files into n8n)
│   ├── price-tracker
│   ├── reddit-to-discord
│   └── daily-briefing
├── weather.py           # Python weather logger
└── guessing_game.py     # Number guessing game
```

---

## n8n projects

### 1. Price Tracker (Amazon / Best Buy)

Watches a product and **alerts me when the price drops below my target**.

**How it works**
1. n8n runs on a schedule **every 4 hours**.
2. n8n runs a **Python script** that uses `requests` and `BeautifulSoup` to open the product page and extract the price.
3. The current price is **logged to a Google Sheet**.
4. If the price is **below my target**, n8n sends:
   - an **email** through Gmail
   - a **Discord message**

   Both include the **product name**, **current price**, and a **direct link**.
5. If the page can't be loaded or the price can't be found, the **error is handled** instead of crashing the workflow.

**Tools:** Schedule Trigger, Execute Command, Google Sheets, IF, Gmail, Discord webhook

---

### 2. Reddit to Discord

Posts **new Reddit posts** about a topic I like straight into my **Discord server**.

**How it works**
1. n8n runs **every hour**.
2. An **HTTP Request** node reads the subreddit's **RSS feed**.
3. A **Google Sheet is used as memory**: n8n checks whether each post was **already sent**.
4. An **IF node** keeps only the **new** posts.
5. New posts are sent to Discord with the **title**, **author** and **link**.

**Tools:** Schedule Trigger, HTTP Request, Google Sheets, IF, Discord webhook (via HTTP Request)

---

### 3. Daily Briefing Bot

An **email every weekday morning** with the **weather** and a **motivational quote**.

**How it works**
1. Runs at **7:30 AM, Monday to Friday** (cron `30 7 * * 1-5`).
2. One HTTP Request gets a **quote** from `api.quotable.io`.
3. Another gets the **weather** for my city from **OpenWeatherMap**.
4. A **Set node** combines both into a formatted message.
5. The **Gmail node** sends it to me.

**Tools:** Schedule Trigger, 2x HTTP Request, Set, Gmail

> **Note:** `api.quotable.io` is sometimes down. If the quote step fails, switch to `https://zenquotes.io/api/random`.

---

## Python projects

### Weather Logger (`weather.py`)

Asks for a **city**, gets the current weather from **OpenWeatherMap**, prints it, and saves a line to `weather_log.txt`.

It shows **temperature in °C and °F**, **condition**, **humidity**, **wind speed**, and the **date and time**. It also handles a **wrong city or API key**, **invalid responses**, and **no internet connection**.

### Number Guessing Game (`guessing_game.py`)

The computer picks a **number from 1 to 100** and you guess it. It tells you **"Too high"** or **"Too low"** until you get it right.

---

## How to set up

### Python scripts

```bash
pip install requests beautifulsoup4
python weather.py
```

Add your own **OpenWeatherMap API key** in the script (free key at https://openweathermap.org/api).

### n8n workflows

1. In n8n, open **Workflows → Import from file** and choose a `.json` file from the `n8n/` folder.
2. Connect your own accounts in each node: **Gmail** and **Google Sheets** (OAuth).
3. Paste your own **Discord webhook URL** where the workflow sends to Discord.
4. Add your **OpenWeatherMap key** where needed.
5. Click **Execute workflow** to test, then switch the workflow to **Active**.

---

## Security note

**No API keys, tokens or webhook URLs are stored in this repo.** They are replaced with placeholders such as `YOUR_DISCORD_WEBHOOK_URL`. Add your own before running anything.

---

## What I learned

- **Scheduling** and chaining steps in n8n
- **Calling APIs** and reading JSON in Python and n8n
- **Scraping web pages** with BeautifulSoup
- Using **Google Sheets** as a simple database
- **Handling errors** so automations don't break silently
