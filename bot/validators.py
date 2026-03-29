VALID_SIDES = ["BUY", "SELL"]
VALID_TYPES = ["MARKET", "LIMIT"]


def validate_inputs(symbol, side, order_type, quantity, price):
    errors = []

    if not symbol or symbol.strip() == "":
        errors.append("Symbol cannot be empty")

    if side.upper() not in VALID_SIDES:
        errors.append(f"Invalid side '{side}'. Must be BUY or SELL.")

    if order_type.upper() not in VALID_TYPES:
        errors.append(f"Invalid order type '{order_type}'. Must be MARKET or LIMIT.")

    if quantity is None or quantity <= 0:
        errors.append("Quantity must be a positive number.")

    if order_type.upper() == "LIMIT":
        if price is None or price <= 0:
            errors.append("Price is required for LIMIT orders and must be greater than 0.")

    return errors
