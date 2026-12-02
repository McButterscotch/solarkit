"""What is a solar system worth?"""

import math

from solarkit._checks import check_fraction, check_positive


def annual_savings_eur(
    yield_kwh: float,
    self_consumption: float,
    buy_price: float,
    feed_in_price: float,
) -> float:
    """Yearly value of the produced energy (EUR).

    Energy used on site saves the buy price; the rest is fed into the grid
    and earns the feed-in price (which may be zero or even negative).
    """
    check_positive(yield_kwh=yield_kwh)
    check_fraction(self_consumption=self_consumption)
    used = yield_kwh * self_consumption
    exported = yield_kwh - used
    return used * buy_price + exported * feed_in_price


def payback_years(investment_eur: float, savings_per_year_eur: float) -> float:
    """Simple payback time in years. Infinite if the system never earns back."""
    check_positive(investment_eur=investment_eur)
    if savings_per_year_eur <= 0:
        return math.inf
    return investment_eur / savings_per_year_eur
