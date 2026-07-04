import argparse

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import *

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)

parser.add_argument("--side", required=True)

parser.add_argument("--type", required=True)

parser.add_argument("--qty", required=True)

parser.add_argument("--price")

args = parser.parse_args()

symbol = args.symbol.upper()

side = validate_side(args.side)

order_type = validate_type(args.type)

qty = validate_quantity(args.qty)

client = BinanceClient().get_client()

manager = OrderManager(client)

print("\nOrder Summary")
print("---------------------")

print("Symbol :", symbol)
print("Side   :", side)
print("Type   :", order_type)
print("Qty    :", qty)

if order_type == "MARKET":

    response = manager.place_market(symbol, side, qty)

else:

    price = validate_price(args.price)

    print("Price  :", price)

    response = manager.place_limit(symbol, side, qty, price)

print("\nOrder Response")

print("-----------------------")

print("Order ID :", response.get("orderId"))

print("Status   :", response.get("status"))

print("Executed :", response.get("executedQty"))

print("Avg Price:", response.get("avgPrice"))

if response and response.get("orderId"):
    print("\nSUCCESS")
else:
    print("\nFAILED")