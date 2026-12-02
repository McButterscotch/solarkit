"""What is a solar system worth for the climate?"""

from solarkit._checks import check_positive


def co2_avoided_tonnes(yield_kwh: float, emission_factor_kg_per_kwh: float) -> float:
    """CO2 avoided (tonnes) by producing `yield_kwh` instead of taking it from the grid.

    The emission factor is a *choice* (grid mix, year, methodology), so the
    caller must always pass it explicitly.
    """
    check_positive(yield_kwh=yield_kwh, emission_factor_kg_per_kwh=emission_factor_kg_per_kwh)
    return yield_kwh * emission_factor_kg_per_kwh / 1000
