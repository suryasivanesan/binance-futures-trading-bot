import argparse
from client import BinanceFuturesClient
from config import logger

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Simplified Trading Bot")
    
    # Optional or Conditional arguments now
    parser.add_argument("--symbol", type=str, help="Target pair (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", type=str, choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--qty", type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (Required for LIMIT orders)")
    
    # Puthu Option for Balance Check
    parser.add_argument("--balance", action="store_true", help="Check account balance")

    args = parser.parse_args()
    bot = BinanceFuturesClient()

    # Scenario 1: Just Check Balance
    if args.balance:
        balance_info = bot.get_balance()
        if balance_info:
            print("\n--- ACCOUNT BALANCE ---")
            print(f"Asset:           {balance_info.get('asset')}")
            print(f"Wallet Balance:  {balance_info.get('balance')} USDT")
            print(f"Available Bal:   {balance_info.get('availableBalance')} USDT")
            print("-----------------------\n")
        else:
            print("\n[!] Could not fetch balance.\n")
        return

    # Scenario 2: Place Trade Order (Old Logic with Input Validation)
    if not (args.symbol and args.side and args.type and args.qty):
        logger.error("Validation Failure: Missing required arguments for placing an order or check --balance.")
        print("\n[!] Error: Please provide order parameters or use --balance.\n")
        return

    if args.type.upper() == "LIMIT" and not args.price:
        logger.error("Validation Failure: LIMIT orders require a --price argument.")
        return

    # Execute Order
    result = bot.place_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.qty,
        price=args.price
    )

    if result:
        print("\n--- ORDER RECEIPT ---")
        print(f"Order ID:     {result.get('orderId')}")
        print(f"Status:       {result.get('status')}")
        print(f"Executed Qty: {result.get('executedQty')}")
        print(f"Avg Price:    {result.get('avgPrice', 'N/A')}")
        print("---------------------\n")
    else:
        print("\n[!] Order Failed. Check 'bot.log' for details.\n")

if __name__ == "__main__":
    main()