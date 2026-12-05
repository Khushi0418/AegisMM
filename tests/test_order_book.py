import pytest
from src.market.order_book import OrderBook

def test_best_prices_and_priority():
    book = OrderBook()
    book.add("buy", 99.0, 2)
    book.add("buy", 100.0, 1)
    book.add("sell", 101.0, 1)
    book.add("sell", 100.5, 1)
    assert book.best_bid() == 100.0
    assert book.best_ask() == 100.5

def test_invalid_order_rejected():
    with pytest.raises(ValueError):
        OrderBook().add("buy", -1, 2)
