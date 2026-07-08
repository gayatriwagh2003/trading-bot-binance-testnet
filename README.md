# Binance Futures Testnet Trading Bot

## Features
- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Command Line Interface
- Logging
- Input Validation
- Error Handling

## Requirements
- Python 3.x
- python-binance
- python-dotenv

## Installation

python -m venv venv

Windows:
venv\Scripts\activate

pip install -r requirements.txt

## Configure

Create a .env file

API_KEY=YOUR_API_KEY
API_SECRET=YOUR_API_SECRET

## Run Examples

Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order

python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 60000

## Assumptions

- Binance Futures Testnet is used.
- API keys are stored securely in a .env file.