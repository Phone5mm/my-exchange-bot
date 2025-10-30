from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Updater, CommandHandler, CallbackQueryHandler
import yfinance as yf
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Currencies to compare against SGD
CURRENCIES = {
    "USD": "USDSGD=X",
    "JPY": "JPYSGD=X",
    "KRW": "KRWSGD=X",
    "EUR": "EURSGD=X",
    "GBP": "GBPSGD=X",
    "CHF": "CHFSGD=X",
    "THB": "THBSGD=X"
}

# ---------- Helper Functions ----------

def fetch_fx_rate(ticker_symbol):
    try:
        ticker = yf.Ticker(ticker_symbol)
        data = ticker.history(period="1d", interval="1m")
        if not data.empty:
            return round(data['Close'].iloc[-1], 4)
        return None
    except Exception:
        return None

def fetch_fx_history(ticker_symbol, period="30d", interval="1d"):
    try:
        ticker = yf.Ticker(ticker_symbol)
        data = ticker.history(period=period, interval=interval)
        if not data.empty:
            return data['Close']
        return None
    except Exception:
        return None

def compute_live_average(close_series):
    if close_series is not None and len(close_series) > 0:
        return round(close_series.mean(), 4)
    return None

def analyze_rate(current_rate, historical_series):
    if current_rate is None:
        return "❌ Cannot fetch rate."

    live_avg = compute_live_average(historical_series)
    if live_avg is None:
        return "❌ Cannot compute live 30-day average."

    if current_rate < live_avg:
        return f"💡 Current rate ({current_rate}) is below 30-day average ({live_avg}). Good time to buy."
    else:
        return f"💡 Current rate ({current_rate}) is above 30-day average ({live_avg}). Consider waiting."

# ---------- Bot Handlers ----------

def start(update, context):
    keyboard = [[InlineKeyboardButton(currency, callback_data=currency)] for currency in CURRENCIES]
    reply_markup = InlineKeyboardMarkup(keyboard)
    update.message.reply_text("Welcome! \nChoose a currency to check live rate vs SGD:", reply_markup=reply_markup)

def button(update, context):
    query = update.callback_query
    query.answer()

    currency = query.data
    if currency not in CURRENCIES:
        query.edit_message_text("❌ Unknown currency.")
        return

    ticker_symbol = CURRENCIES[currency]
    current_rate = fetch_fx_rate(ticker_symbol)
    historical_series = fetch_fx_history(ticker_symbol)
    suggestion = analyze_rate(current_rate, historical_series)

    message = f"💵 {currency}/SGD Rates:\n"
    if current_rate:
        sgd_to_currency = round(1 / current_rate, 4)
        message += f"1 {currency} → SGD: {current_rate}\n"
        message += f"1 SGD → {currency}: {sgd_to_currency}\n"
    else:
        message += "❌ Cannot fetch live rate.\n"

    if historical_series is not None:
        message += f"📊 30-day Avg: {compute_live_average(historical_series)}\n"
    message += f"{suggestion}"

    query.edit_message_text(message)

# ---------- Main ----------

def main():
    if not BOT_TOKEN:
        print("❌ BOT_TOKEN not found in environment variables.")
        return

    updater = Updater(BOT_TOKEN)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CallbackQueryHandler(button))

    print("Bot started...")
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
