# Trading Bot CLI

A simple Python CLI trading bot for Binance Futures Testnet.

## Features

- Place MARKET orders
- Place LIMIT orders
- Input validation
- Logging support
- CLI-based interaction

## Technologies Used

- Python
- argparse
- python-binance
- python-dotenv

## Project Structure

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md

## Installation

```bash
pip install -r requirements.txt
```

## Example Commands

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000
```

## Logging

Logs are stored in:

```bash
trading_bot.log
```
## Note

Binance Testnet API key generation required KYC verification during implementation.

Therefore, mock order responses were used to demonstrate:
- CLI functionality
- order execution flow
- validation
- logging
- project structure