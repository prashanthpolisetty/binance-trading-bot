import argparse
from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_side, validate_order_type, validate_quantity
from bot.logging_config import logger

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading symbol, e.g., BTCUSDT")
    parser.add_argument("--side", required=True, help="Order side: BUY or SELL")
    parser.add_argument("--type", required=True, help="Order type: MARKET or LIMIT")
    parser.add_argument("--qty", required=True, help="Order quantity")
    parser.add_argument("--price", help="Order price (required for LIMIT orders)")
    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.qty)

        if args.type.upper() == "LIMIT" and not args.price:
            raise ValueError("Price required for LIMIT")

        client = get_client()
        result = place_order(
            client,
            args.symbol.upper(),
            args.side.upper(),
            args.type.upper(),
            args.qty,
            args.price
        )
        
        print("\nOrder Request Summary:")
        print(f"Symbol: {args.symbol.upper()}")
        print(f"Side: {args.side.upper()}")
        print(f"Type: {args.type.upper()}")
        print(f"Quantity: {args.qty}")
        if args.price:
             print(f"Price: {args.price}")

        print("\nOrder Response Details:")
        print("Success: Order placed successfully.")
        print("Order ID:", result.get("orderId"))
        print("Status:", result.get("status"))
        if result.get("executedQty"):
             print("Executed Qty:", result.get("executedQty"))
        if result.get("avgPrice") and float(result.get("avgPrice")) > 0:
             print("Avg Price:", result.get("avgPrice"))
             
    except Exception as e:
        print(f"\nError: {str(e)}")

if __name__ == "__main__":
    main()
