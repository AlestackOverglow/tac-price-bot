
# TAC Price Telegram Bot

This is a Telegram bot that provides the current price of the TAC cryptocurrency using the CoinGecko API, with a fallback to CoinMarketCap in case of rate limits. The bot supports two commands: `/price` to fetch the TAC price in a specified currency (defaults to USD) and `/help` to display usage information in English and Russian. The bot is designed to work only in group chats and will prompt users to add it to a group if used in a private chat.

**Author**: @givemename

## Features
- **Fetch TAC Price**: Use `/price [currency]` to get the current TAC price (e.g., `/price` for USD or `/price eur` for EUR).
- **Multilingual Help**: The `/help` command provides instructions in both English and Russian.
- **Group Chat Only**: The bot works exclusively in group chats and informs users to add it to a group if used in a private chat.
- **Secure Configuration**: The bot token and API key are loaded from a `.env` file for secure storage.
- **Rate Limit Handling**: Falls back to CoinMarketCap API if CoinGecko returns a "Too Many Requests" error.

## Prerequisites
- Python 3.8 or higher
- A Telegram bot token (obtained from [BotFather](https://t.me/BotFather))
- An API key for CoinMarketCap ([pro.coinmarketcap.com](https://pro.coinmarketcap.com))
- Ubuntu (or another Linux-based system) for systemd setup (optional)

## Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/your-username/tac-price-bot.git
   cd tac-price-bot
   ```

2. **Set Up a Virtual Environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install python-telegram-bot requests python-dotenv
   ```

4. **Create a `.env` File**:
   In the project root, create a `.env` file:
   ```bash
   nano .env
   ```
   Add the following:
   ```env
   BOT_TOKEN=your_bot_token_here
   COINMARKETCAP_API_KEY=your_coinmarketcap_api_key
   ```
   Save and secure the file:
   ```bash
   chmod 600 .env
   ```

5. **Run the Bot**:
   ```bash
   python bot.py
   ```

## Usage
Add the bot to a Telegram group chat or supergroup and grant it permission to read messages. The bot will not respond to commands in private chats and will instead prompt users to add it to a group. Available commands:
- `/price`: Get the current TAC price USD. 
- `/price [currency]`: Get the current TAC price. Defaults to USD. Example: `/price eur`
- `/help`: Display help information in English and Russian.

Supported currencies depend on the APIs used (e.g., `usd`, `eur`, `btc`, `eth`).

## Setting Up Autostart on Ubuntu (Systemd)
To run the bot automatically on system startup:

1. **Create a Systemd Service File**:
   ```bash
   sudo nano /etc/systemd/system/tac-price-bot.service
   ```
   Add the following, replacing `your_username` and `/path/to/tac_price_bot`:
   ```ini
   [Unit]
   Description=TAC Price Telegram Bot
   After=network.target

   [Service]
   User=your_username
   Group=your_username
   WorkingDirectory=/path/to/tac_price_bot
   ExecStart=/path/to/tac_price_bot/venv/bin/python /path/to/tac_price_bot/bot.py
   EnvironmentFile=/path/to/tac_price_bot/.env
   Restart=always
   RestartSec=10

   [Install]
   WantedBy=multi-user.target
   ```

2. **Enable and Start the Service**:
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl enable tac-price-bot.service
   sudo systemctl start tac-price-bot.service
   ```

3. **Check Service Status**:
   ```bash
   sudo systemctl status tac-price-bot.service
   ```

4. **View Logs**:
   ```bash
   journalctl -u tac-price-bot.service -b
   ```

## Contact
For questions or support, contact the author: @givemename
