import argparse

from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_order

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price", required=False)

args = parser.parse_args()

side = args.side.upper()
order_type = args.type.upper()

is_valid, message = validate_order(
    side,
    order_type,
    args.quantity
)

if not is_valid:
    print(message)

else:

    if order_type == "MARKET":

        place_market_order(
            args.symbol.upper(),
            side,
            args.quantity
        )

    elif order_type == "LIMIT":

        place_limit_order(
            args.symbol.upper(),
            side,
            args.quantity,
            args.price
        )