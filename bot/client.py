import hashlib
import hmac
import time

import requests

from bot.logging_config import setup_logger

logger = setup_logger("client")

BASE_URL = "https://testnet.binancefuture.com"


class BinanceClient:
    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})

    def _sign(self, params):
        query_string = "&".join([f"{k}={v}" for k, v in params.items()])
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        return signature

    def post(self, endpoint, params):
        params["timestamp"] = int(time.time() * 1000)
        params["signature"] = self._sign(params)

        url = BASE_URL + endpoint
        logger.debug(f"POST {url}")
        logger.debug(f"Request params: { {k: v for k, v in params.items() if k != 'signature'} }")

        try:
            resp = self.session.post(url, params=params, timeout=10)
            logger.debug(f"Response status: {resp.status_code}")
            logger.debug(f"Response body: {resp.text}")
            resp.raise_for_status()
            return resp.json()

        except requests.exceptions.ConnectionError:
            logger.error("Could not connect to Binance testnet. Check your internet connection.")
            raise

        except requests.exceptions.Timeout:
            logger.error("Request timed out.")
            raise

        except requests.exceptions.HTTPError:
            logger.error(f"HTTP error {resp.status_code}: {resp.text}")
            raise
