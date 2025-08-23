import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import requests
from uuid import uuid4
from dotenv import load_dotenv
import os


logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)


load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
COINMARKETCAP_API_KEY = os.getenv("COINMARKETCAP_API_KEY")

# check chat type
def is_group_chat(update: Update) -> bool:
    chat_type = update.message.chat.type
    return chat_type in ["group", "supergroup"]

# CoinGecko
def get_tac_price_coingecko(currency="usd"):
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids=tac&vs_currencies={currency.lower()}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        if "tac" in data and currency.lower() in data["tac"]:
            return data["tac"][currency.lower()]
        return None
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 429:
            logger.warning("CoinGecko: Too Many Requests")
            return "too_many_requests"
        logger.error(f"CoinGecko API error: {e}")
        return None
    except requests.RequestException as e:
        logger.error(f"CoinGecko request error: {e}")
        return None

# CoinMarketCap
def get_tac_price_coinmarketcap(currency="usd"):
    if not COINMARKETCAP_API_KEY:
        logger.error("CoinMarketCap API key not found in .env")
        return None
    try:
        url = "https://pro-api.coinmarketcap.com/v1/cryptocurrency/quotes/latest"
        headers = {"X-CMC_PRO_API_KEY": COINMARKETCAP_API_KEY}
        params = {"id": "37338", "convert": currency.upper()}  # TAC ID on CoinMarketCap
        response = requests.get(url, headers=headers, params=params, timeout=5)
        response.raise_for_status()
        data = response.json()
        if "data" in data and "37338" in data["data"]:
            return data["data"]["37338"]["quote"][currency.upper()]["price"]
        return None
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 429:
            logger.warning("CoinMarketCap: Too Many Requests")
            return "too_many_requests"
        logger.error(f"CoinMarketCap API error: {e}")
        return None
    except requests.RequestException as e:
        logger.error(f"CoinMarketCap request error: {e}")
        return None

# get TAC price
def get_tac_price(currency="usd"):
    # try CoinGecko
    price = get_tac_price_coingecko(currency)
    if price and price != "too_many_requests":
        return price
    if price == "too_many_requests":
        logger.info("Falling back to CoinMarketCap due to CoinGecko rate limit")
        # try CoinMarketCap
        price = get_tac_price_coinmarketcap(currency)
        if price and price != "too_many_requests":
            return price
    return None

# /price
async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_group_chat(update):
        await update.message.reply_text(
            "This bot can only be used in group chats. Please add me to a group chat to use my commands!\n"
            "Этот бот работает только в групповых чатах. Добавьте меня в групповой чат, чтобы использовать команды!"
        )
        return
    

    currency = "usd" if not context.args else context.args[0].lower()   
    price = get_tac_price(currency)
    if price is not None:
        await update.message.reply_text(f"Цена TAC в {currency.upper()}: {price:.6f} {currency.upper()}")
    else:
        await update.message.reply_text(f"Не удалось получить цену TAC в {currency.upper()}. Проверьте валюту или попробуйте позже.")

# /help
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_group_chat(update):
        await update.message.reply_text(
            "This bot can only be used in group chats. Please add me to a group chat to use my commands!\n"
            "Этот бот работает только в групповых чатах. Добавьте меня в групповой чат, чтобы использовать команды!"
        )
        return
    
    help_text = (
        "📚 *Справка по боту / Bot Help*\n\n"
        "🇷🇺 *Русский:*\n"
        "Этот бот предоставляет информацию о цене криптовалюты TAC.\n\n"
        "📋 *Доступные команды:*\n"
        "/price [валюта] - Получить текущую цену TAC. По умолчанию в USD.\n"
        "   Пример: `/price` или `/price eur`\n"
        "   Поддерживаемые валюты: usd, eur, btc, eth и другие (зависят от CoinGecko API).\n"
        "/help - Показать это сообщение.\n\n"
        "🇬🇧 *English:*\n"
        "This bot provides information about the price of the TAC cryptocurrency.\n\n"
        "📋 *Available commands:*\n"
        "/price [currency] - Get the current price of TAC. Defaults to USD.\n"
        "   Example: `/price` or `/price eur`\n"
        "   Supported currencies: usd, eur, btc, eth, and others (depends on CoinGecko API).\n"
        "/help - Show this message.\n\n"
        "👤 *Автор / Author*: @givemename"
    )
    await update.message.reply_text(help_text, parse_mode='Markdown')


def main():

    if not BOT_TOKEN:
        logger.error("Токен бота не найден в .env файле!")
        return
    
    application = Application.builder().token(BOT_TOKEN).build()
    
    application.add_handler(CommandHandler("price", price))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("start", help_command))

    application.run_polling()

if __name__ == '__main__':
    main()