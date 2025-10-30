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