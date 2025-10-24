# Telegram Bot Project

## Overview
This is a Python-based Telegram bot project using the python-telegram-bot library. The project provides a basic structure for building custom Telegram bots.

**Current State**: Initial setup complete with starter template code. Ready for customization.

**Purpose**: To provide a clean foundation for building a Telegram bot where the user can implement their own custom functionality.

## Recent Changes
- **October 24, 2025**: Initial project setup
  - Installed Python 3.11
  - Added python-telegram-bot and python-dotenv dependencies
  - Created basic bot structure with example handlers
  - Set up environment variable configuration
  - Added .gitignore for Python projects

## Project Architecture

### Dependencies
- **python-telegram-bot (v22.5)**: Modern async library for Telegram Bot API
- **python-dotenv**: Environment variable management from .env files

### File Structure
```
.
├── main.py              # Main bot entry point
├── .env                 # Environment variables (not in git)
├── .env.example         # Template for environment variables
├── pyproject.toml       # Python dependencies (managed by uv)
├── README.md            # User-facing documentation
└── .gitignore          # Python gitignore patterns
```

### Environment Variables
- `BOT_TOKEN`: Telegram bot token from @BotFather (required)

## User Preferences
- User prefers to write their own code
- Project serves as a foundation/starter template

## Running the Bot
The bot requires a `BOT_TOKEN` to be set before it can run. Users can:
1. Create a `.env` file with `BOT_TOKEN=your_token`
2. Or use Replit Secrets to set `BOT_TOKEN`

Run with: `python main.py`
