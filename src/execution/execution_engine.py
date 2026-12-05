
class ExecutionEngine:
    """Simulates market-maker fills against aggressive market orders."""

    def __init__(self, fee_bps=1.0, max_inventory=20):
        self.fee_rate = fee_bps / 10000.0
        self.max_inventory = max_inventory
        self.cash = 0.0
        self.inventory = 0
        self.fills = 0
        self.fees = 0.0

    def process(self, quote, trade_sign, mid, trade_volume):
        qty = 0
        price = 0.0

        # Available incoming market order volume
        available_volume = max(0, int(trade_volume))

        # Aggressive buyer lifts our ask: we SELL.
        if trade_sign > 0 and quote.ask_size > 0:
            if quote.ask <= mid + 0.08:
                available_inventory = self.max_inventory + self.inventory

                qty = min(
                    quote.ask_size,
                    available_inventory,
                    available_volume
                )
                price = quote.ask

                self.cash += qty * price
                self.inventory -= qty

        # Aggressive seller hits our bid: we BUY.
        elif trade_sign < 0 and quote.bid_size > 0:
            if quote.bid >= mid - 0.08:
                available_inventory = self.max_inventory - self.inventory

                qty = min(
                    quote.bid_size,
                    available_inventory,
                    available_volume
                )
                price = quote.bid

                self.cash -= qty * price
                self.inventory += qty

        if qty <= 0:
            return 0

        fee = qty * price * self.fee_rate
        self.cash -= fee
        self.fees += fee
        self.fills += 1

        return qty

    def mark_to_market(self, mid):
        return self.cash + self.inventory * mid
