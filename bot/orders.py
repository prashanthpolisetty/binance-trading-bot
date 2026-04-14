from bot.logging_config import logger

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logger.info(f"Request: {symbol} {side} {order_type} {quantity} {price}")
        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol, 
                side=side, 
                type=order_type, 
                quantity=quantity
            )
        else:
            response = client.futures_create_order(
                symbol=symbol, 
                side=side, 
                type=order_type,
                quantity=quantity, 
                price=price, 
                timeInForce="GTC"
            )
        logger.info(f"Response: {response}")
        return response
    except Exception as e:
        logger.error(str(e))
        raise
