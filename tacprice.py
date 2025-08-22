import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import requests
from uuid import uuid4
from dotenv import load_dotenv
import os


load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

def get_tac_price(currency="usd"):
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids=tac&vs_currencies={currency.lower()}"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        if "tac" in data and currency.lower() in data["tac"]:
            return data["tac"][currency.lower()]
        else:
            return None
    except requests.RequestException as e:
        logger.error(f"Error while requesting API: {e}")
        return None


async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):

    currency = "usd" if not context.args else context.args[0].lower()
    
    price = get_tac_price(currency)
    
    if price is not None:
        await update.message.reply_text(f"TAC/{currency.upper()}: {price:.6f} {currency.upper()}")
    else:
        await update.message.reply_text(f"Не удалось получить цену TAC в {currency.upper()}. Проверьте валюту или попробуйте позже.")

# Обработчик команды /help
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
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
        logger.error("Bot token not found in .env file!")
        return

    application = Application.builder().token(BOT_TOKEN).build()
    
    application.add_handler(CommandHandler("price", price))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("start", help_command))
    application.run_polling()

if __name__ == '__main__':
    main()