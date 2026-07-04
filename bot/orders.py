from bot.logging_config import logger


class OrderManager:

    def __init__(self, client):
        self.client = client

    def place_market(self, symbol, side, qty):
        try:
            logger.info(f"MARKET REQUEST | Symbol: {symbol} | Side: {side} | Qty: {qty}")

            # Place Market Order
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=qty
            )

            logger.info(f"Initial Response: {order}")

            # Get updated order details
            updated_order = self.client.futures_get_order(
                symbol=symbol,
                orderId=order["orderId"]
            )

            logger.info(f"Updated Response: {updated_order}")

            return updated_order

        except Exception as e:
            logger.error(f"MARKET ORDER ERROR: {e}")
            raise

    def place_limit(self, symbol, side, qty, price):
        try:
            logger.info(
                f"LIMIT REQUEST | Symbol: {symbol} | Side: {side} | Qty: {qty} | Price: {price}"
            )

            # Place Limit Order
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=qty,
                price=price,
                timeInForce="GTC"
            )

            logger.info(f"Initial Response: {order}")

            # Get updated order details
            updated_order = self.client.futures_get_order(
                symbol=symbol,
                orderId=order["orderId"]
            )

            logger.info(f"Updated Response: {updated_order}")

            return updated_order

        except Exception as e:
            logger.error(f"LIMIT ORDER ERROR: {e}")
            raise