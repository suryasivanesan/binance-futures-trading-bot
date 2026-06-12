import time
import hmac
import hashlib
import requests
from config import BASE_URL, API_KEY, API_SECRET, logger

class BinanceFuturesClient:
    def __init__(self):
        self.headers = {"X-MBX-APIKEY": API_KEY}

    def _sign(self, params: dict) -> str:
        query_string = "&".join([f"{k}={v}" for k, v in params.items()])
        return hmac.new(API_SECRET.encode('utf-8'), query_string.encode('utf-8'), hashlib.sha256).hexdigest()

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        url = f"{BASE_URL}/fapi/v1/order"
        
        # Base Parameters
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
            "timestamp": int(time.time() * 1000),
            "recvWindow": 5000
        }
        
        if order_type.upper() == "LIMIT":
            if not price:
                raise ValueError("Price is required for LIMIT orders.")
            params["price"] = price
            params["timeInForce"] = "GTC" # Good 'Til Cancelled

        # Generate Signature
        params["signature"] = self._sign(params)
        
        logger.info(f"Sending Order Request: {side} {quantity} {symbol} ({order_type})")
        
        try:
            response = requests.post(url, headers=self.headers, data=params)
            res_data = response.json()
            
            if response.status_code == 200:
                logger.info(f"Order SUCCESS: ID {res_data.get('orderId')} | Status: {res_data.get('status')}")
                return res_data
            else:
                logger.error(f"API Error: {res_data.get('msg')} (Code: {res_data.get('code')})")
                return None
                
        except Exception as e:
            logger.error(f"Network or System Error: {str(e)}")
            return None
        
    def get_balance(self):
        url = f"{BASE_URL}/fapi/v2/balance"
        
        params = {
            "timestamp": int(time.time() * 1000),
            "recvWindow": 5000
        }
        
        params["signature"] = self._sign(params)
        
        logger.info("Fetching Account Balance...")
        
        try:
            response = requests.get(url, headers=self.headers, params=params)
            res_data = response.json()
            
            if response.status_code == 200:
                # it returns a list of balances, we look for USDT
                for asset in res_data:
                    if asset.get("asset") == "USDT":
                        return asset
                return res_data[0] if res_data else None
            else:
                logger.error(f"API Error: {res_data.get('msg')}")
                return None
        except Exception as e:
            logger.error(f"Network Error: {str(e)}")
            return None   