import os
import logging

# API Configuration (Use environment variables or hardcode for testnet)
API_KEY = os.getenv("BINANCE_API_KEY", "USE DEMO KEY FOR TESTNET ONLY - DO NOT USE REAL KEY")
API_SECRET = os.getenv("BINANCE_SECRET_KEY", "USE DEMO KEY FOR TESTNET ONLY - DO NOT USE REAL KEY")
BASE_URL = "https://testnet.binancefuture.com"

# Logging Configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("bot.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("TradingBot")