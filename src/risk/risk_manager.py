
class RiskManager:
    def __init__(self, max_inventory=20, max_drawdown=100.0):
        self.max_inventory = int(max_inventory)
        self.max_drawdown = float(max_drawdown)
        self.peak_pnl = 0.0
        self.halted = False

    def check(self, inventory, pnl):
        self.peak_pnl = max(self.peak_pnl, float(pnl))
        drawdown = self.peak_pnl - float(pnl)

        # Only a drawdown breach triggers a global halt.
        # Inventory limits are enforced per side.
        if drawdown >= self.max_drawdown:
            self.halted = True

        return not self.halted

    def allowed_size(self, side, inventory, requested):
        if self.halted:
            return 0

        if side == "buy":
            return max(
                0, min(int(requested),
                       self.max_inventory - inventory)
            )

        if side == "sell":
            return max(
                0, min(int(requested),
                       self.max_inventory + inventory)
            )

        raise ValueError("side must be buy or sell")
