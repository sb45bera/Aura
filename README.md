# Telegram Bot

A Python-based Telegram bot using the python-telegram-bot library.

## Setup

1. Get your bot token from [@BotFather](https://t.me/botfather) on Telegram:
   - Send `/newbot` to BotFather
   - Follow the instructions to create your bot
   - Copy the API token you receive

2. Set up your environment variables:
   - Create a `.env` file in the project root
   - Add your bot token: `BOT_TOKEN=your_token_here`
   - Or use the Secrets tab in Replit to add `BOT_TOKEN`

3. Run the bot:
   - Click the Run button, or
   - Execute `python main.py` in the shell

## Project Structure

- `main.py` - Main bot file where you'll write your bot logic
- `.env` - Your environment variables (not committed to git)
- `.env.example` - Template for environment variables
- `pyproject.toml` - Python dependencies managed by uv

## Customize Your Bot

The starter code in `main.py` includes:
- Basic command handlers (`/start`, `/help`)
- Message handler for text messages
- Ready for you to add your own features!

## Resources

- [python-telegram-bot Documentation](https://docs.python-telegram-bot.org/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
