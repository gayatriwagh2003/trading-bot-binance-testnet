from binance.enums import *
from bot.client import get_client
from bot.logging_config import logger

client = get_client()

def place_market_order(symbol, side, quantity):
    logger.info(f"MARKET Order -> {symbol} {side} {quantity}")

    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type=FUTURE_ORDER_TYPE_MARKET,
        quantity=quantity
    )

    logger.info(order)
    return order


def place_limit_order(symbol, side, quantity, price):
    logger.info(f"LIMIT Order -> {symbol} {side} {quantity} @ {price}")

    order = client.futures_create_order(
        symbol=symbol,
        side=side,
        type=FUTURE_ORDER_TYPE_LIMIT,
        quantity=quantity,
        price=price,
        timeInForce="GTC"
    )

    logger.info(order)
    return order