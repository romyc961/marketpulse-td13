import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_price_change,
    calculate_relative_performance,
)


@pytest.fixture
def prices():
    return [
        {"date": "2026-01-02", "ticker": "AAPL", "close": 80},
        {"date": "2026-01-03", "ticker": "AAPL", "close": 100},
    ]


def test_align_series_keeps_only_shared_dates_in_order(prices):
    benchmark = [
        {"date": "2026-01-03", "ticker": "SPX", "close": 6000},
        {"date": "2026-01-02", "ticker": "SPX", "close": 5900},
        {"date": "2026-01-04", "ticker": "SPX", "close": 6100},
    ]
    assert align_series(prices[::-1], benchmark) == (prices, benchmark[1::-1])


def test_period_return_matches_known_value(prices):
    assert calculate_period_return(prices) == pytest.approx(25)


def test_base_100_with_one_observation(prices):
    assert calculate_base_100(prices[:1]) == [
        {"date": "2026-01-02", "ticker": "AAPL", "value": 100}
    ]


def test_period_return_rejects_zero_starting_close(prices):
    prices[0]["close"] = 0
    with pytest.raises(ZeroDivisionError):
        calculate_period_return(prices)


def test_relative_performance_is_in_percentage_points():
    assert calculate_relative_performance(6.48, 2.15) == pytest.approx(4.33)


def test_price_change_uses_original_price_units(prices):
    assert calculate_price_change(prices) == 20


def test_price_change_rejects_empty_series():
    with pytest.raises(ValueError, match="At least one price is required"):
        calculate_price_change([])
