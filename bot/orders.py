from bot.logging_config import logger


def place_market_order(symbol, side, quantity):

    order = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity,
        "status": "SUCCESS"
    }

    logger.info(f"Market order placed: {order}")

    print("Market order placed successfully!")
    print(order)


def place_limit_order(symbol, side, quantity, price):

    order = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "status": "SUCCESS"
    }

    logger.info(f"Limit order placed: {order}")

    print("Limit order placed successfully!")
    print(order)