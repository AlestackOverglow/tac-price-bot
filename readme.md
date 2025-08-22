# TAC Price Telegram Bot

This is a Telegram bot that provides the current price of the TAC cryptocurrency using the CoinGecko API. The bot supports two commands: `/price` to fetch the TAC price in a specified currency (defaults to USD) and `/help` to display usage information in English and Russian.

**Author**: @givemename

## Features
- **Fetch TAC Price**: Use `/price [currency]` to get the current TAC price (e.g., `/price` for USD or `/price eur` for EUR).
- **Multilingual Help**: The `/help` command provides instructions in both English and Russian.
- **Secure Configuration**: The bot token is loaded from a `.env` file for secure storage.
- **Systemd Integration**: Instructions for running the bot as a systemd service on Ubuntu for automatic startup.

## Prerequisites
- Python 3.8 or higher
- A Telegram bot token (obtained from [BotFather](https://t.me/BotFather))
- Ubuntu (or another Linux-based system) for systemd setup (optional)

## Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/AlestackOverglow/tac-price-bot.git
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
   Add your Telegram bot token:
   ```env
   BOT_TOKEN=your_bot_token_here
   ```
   Save and secure the file:
   ```bash
   chmod 600 .env
   ```

5. **Run the Bot**:
   ```bash
   python3 bot.py
   ```

## Usage
Add the bot to a Telegram chat and grant it permission to read messages. Available commands:
- `/price [currency]`: Get the current TAC price USD
- `/price [currency]`: Get the current TAC price. Defaults to USD. Example: `/price eur`
- `/help`: Display help information in English and Russian.

Supported currencies depend on the [CoinGecko API](https://www.coingecko.com/en/api) (e.g., `usd`, `eur`, `btc`, `eth`).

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



