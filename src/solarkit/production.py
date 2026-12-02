"""How much energy does a solar system produce?"""

from solarkit._checks import check_fraction, check_positive


def system_size_kwp(n_panels: int, panel_wp: float) -> float:
    """Peak power of a system in kWp: number of panels x watt-peak per panel."""
    check_positive(n_panels=n_panels, panel_wp=panel_wp)
    return n_panels * panel_wp / 1000


def annual_yield_kwh(kwp: float, specific_yield: float, orientation_factor: float = 1.0) -> float:
    """Energy produced in one year (kWh).

    kwp                 peak power of the system
    specific_yield      kWh per kWp per year at the location (south-facing)
    orientation_factor  1.0 = optimal south; lower for east-west or flat roofs
    """
    check_positive(kwp=kwp, specific_yield=specific_yield)
    check_fraction(orientation_factor=orientation_factor)
    return kwp * specific_yield * orientation_factor


def lifetime_yield_kwh(first_year_kwh: float, years: int, degradation: float) -> float:
    """Total energy over the lifetime, with panels losing `degradation` per year."""
    check_positive(first_year_kwh=first_year_kwh, years=years)
    check_fraction(degradation=degradation)
    return sum(first_year_kwh * (1 - degradation) ** year for year in range(years))
