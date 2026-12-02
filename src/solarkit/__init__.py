"""solarkit - a tiny demo SDK.

The SDK stores *methods*: general, tested, documented building blocks for
solar calculations. It does not know whether you are a homeowner, an energy
cooperative or a municipality, and it does not pick your prices, location
or emission factor. That is the job of whoever *uses* the SDK.
"""

from solarkit.production import annual_yield_kwh, lifetime_yield_kwh, system_size_kwp
from solarkit.finance import annual_savings_eur, payback_years
from solarkit.climate import co2_avoided_tonnes

__all__ = [
    "annual_savings_eur",
    "annual_yield_kwh",
    "co2_avoided_tonnes",
    "lifetime_yield_kwh",
    "payback_years",
    "system_size_kwp",
]
