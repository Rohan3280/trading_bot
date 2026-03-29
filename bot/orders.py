from bot.logging_config import setup_logger

logger = setup_logger("orders")


def place_order(client, symbol, side, order_type, quantity, price=None):
    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
    }

    if order_type.upper() == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    if price:
        logger.info(f"Placing {order_type} {side} | {symbol} | qty={quantity} price={price}")
    else:
        logger.info(f"Placing {order_type} {side} | {symbol} | qty={quantity}")

    response = client.post("/fapi/v1/order", params)
    return response
