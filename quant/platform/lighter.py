# -*- coding:utf-8 -*-

"""
Lighter (zkLighter perpetuals DEX) Trade module. SKELETON - perpetual only.
https://docs.lighter.xyz/

Project: alphahunter
Description: Asynchronous driven quantitative trading framework

Requires Python 3.8+ and the official SDK: https://github.com/elliottech/lighter-python
"""

from quant.gateway import ExchangeGateway
from quant.state import State
from quant.tasks import SingleTask
from quant.const import INDICATE_ORDER, INDICATE_ASSET, INDICATE_POSITION
from quant.order import ORDER_TYPE_LIMIT
from quant.utils import logger

__all__ = ("LighterTrader",)

NOT_IMPLEMENTED = "lighter: not implemented yet"


class LighterTrader(ExchangeGateway):
    """Lighter perpetual futures gateway.

    kwargs (same as other gateways): platform, symbols, strategy, account,
    access_key, secret_key, cb.
    For Lighter, `account` should be the account index; `access_key` the API key
    index, `secret_key` the API private key (to be confirmed against the SDK).
    """

    HOST = "https://mainnet.zklighter.elliot.ai"

    def __init__(self, **kwargs):
        self.cb = kwargs["cb"]
        self._platform = kwargs.get("platform")
        self._symbols = kwargs.get("symbols")
        self._strategy = kwargs.get("strategy")
        self._account = kwargs.get("account")
        self._access_key = kwargs.get("access_key")
        self._secret_key = kwargs.get("secret_key")

        state = None
        if not self._platform:
            state = State(self._platform, self._account, "param platform miss")
        elif self._account and (not self._access_key or not self._secret_key):
            state = State(self._platform, self._account, "param access_key or secret_key miss")
        elif not self._strategy:
            state = State(self._platform, self._account, "param strategy miss")
        elif not self._symbols:
            state = State(self._platform, self._account, "param symbols miss")
        if state:
            logger.error(state, caller=self)
            SingleTask.run(self.cb.on_state_update_callback, state)
            return

        # TODO: create lighter.ApiClient / SignerClient here (SDK, Python 3.8+)
        # TODO: websocket for market data (orderbook, trades) and account updates

    @staticmethod
    def mapping_layer():
        # TODO: map system symbols (e.g. "BTC/USDC") to Lighter market ids/symbols
        return None

    @property
    def rest_api(self):
        return None  # TODO

    async def get_orders(self, symbol):
        return None, NOT_IMPLEMENTED  # TODO: open orders of the account for the market

    async def get_assets(self):
        return None, NOT_IMPLEMENTED  # TODO: collateral -> Asset({"USDC": {...}})

    async def get_position(self, symbol):
        return None, NOT_IMPLEMENTED  # TODO: build Position (see ftx.py get_position)

    async def get_symbol_info(self, symbol):
        return None, NOT_IMPLEMENTED  # TODO: SymbolInfo from market details (tick sizes)

    async def create_order(self, symbol, action, price, quantity, order_type=ORDER_TYPE_LIMIT, *args, **kwargs):
        return None, NOT_IMPLEMENTED  # TODO: signed order via SignerClient

    async def revoke_order(self, symbol, *order_nos):
        return None, NOT_IMPLEMENTED  # TODO: signed cancel via SignerClient

    async def invalid_indicate(self, symbol, indicate_type):
        if indicate_type in (INDICATE_ORDER, INDICATE_ASSET, INDICATE_POSITION):
            return True, None  # TODO: re-fetch and fire the matching callback
        logger.error("indicate_type error! indicate_type:", indicate_type, caller=self)
        return False, "indicate_type error"
