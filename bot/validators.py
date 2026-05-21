def validate_order(side, order_type, quantity):

    valid_sides = ["BUY", "SELL"]
    valid_types = ["MARKET", "LIMIT"]

    if side not in valid_sides:
        return False, "Invalid side"

    if order_type not in valid_types:
        return False, "Invalid order type"

    try:
        quantity = float(quantity)

        if quantity <= 0:
            return False, "Quantity must be greater than 0"

    except:
        return False, "Quantity must be a number"

    return True, "Validation successful"