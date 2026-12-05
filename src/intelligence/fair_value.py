def microprice(best_bid, best_ask, bid_volume, ask_volume):
    """Volume-weighted microprice; falls back to mid if depth is empty."""
    if best_bid is None or best_ask is None:
        raise ValueError("Both bid and ask are required")
    denom = bid_volume + ask_volume
    mid = (best_bid + best_ask) / 2
    if denom <= 0:
        return mid
    return (best_ask * bid_volume + best_bid * ask_volume) / denom

def order_flow_imbalance(bid_volume, ask_volume):
    denom = bid_volume + ask_volume
    return 0.0 if denom <= 0 else (bid_volume - ask_volume) / denom
