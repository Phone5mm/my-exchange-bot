# Telegram Currency Exchange Bot

A Telegram bot that provides live foreign exchange rates for multiple currencies against **SGD (Singapore Dollar)**, and compares the current rate with the **30-day historical average** to give simple buy/sell suggestions.  

Built with **Python**, **python-telegram-bot**, and **yfinance**.

---

## Features

- Check **live exchange rates** for:
  - USD, JPY, KRW, EUR, GBP, CHF, THB
- Compute **30-day average rates** for each currency
- Provide simple **buy/sell suggestion** based on comparison with 30-day average
- Inline keyboard interface for easy selection of currency in Telegram

---

## Demo

/start
- Shows a list of currencies.
- Clicking a currency fetches the latest rate vs SGD, the inverse rate (SGD → Currency), the 30-day average, and a suggestion.

---

## Installation

1. Clone this repository:

```bash
git clone https://github.com/<your-username>/my-exchange-bot.git
cd my-exchange-bot

2. Create a virtual environment (optional):

python3 -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

3. Install required packages:
pip install -r requirements.txt

python-telegram-bot==20.3
yfinance
pandas
python-dotenv

4. Set your Telegram bot token in a .env file:
BOT_TOKEN=your_telegram_bot_token_here

5. Run the bot:
python bot.py

---

Usage

Open Telegram and search for your bot by its username.
Send /start to get the currency selection menu.
Tap a currency button to view:
Current exchange rate
Inverse rate (SGD → Currency)
30-day average rate
Buy/sell suggestion