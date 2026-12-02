import math

import pytest

from solarkit import (
    annual_savings_eur,
    annual_yield_kwh,
    co2_avoided_tonnes,
    lifetime_yield_kwh,
    payback_years,
    system_size_kwp,
)


def test_system_size():
    assert system_size_kwp(10, 400) == pytest.approx(4.0)


def test_annual_yield():
    assert annual_yield_kwh(4, 900) == pytest.approx(3600)
    assert annual_yield_kwh(4, 900, orientation_factor=0.5) == pytest.approx(1800)


def test_annual_yield_rejects_bad_orientation():
    with pytest.raises(ValueError):
        annual_yield_kwh(4, 900, orientation_factor=1.3)


def test_lifetime_yield_without_degradation():
    assert lifetime_yield_kwh(1000, 10, degradation=0) == pytest.approx(10_000)


def test_lifetime_yield_with_degradation():
    assert lifetime_yield_kwh(1000, 2, degradation=0.1) == pytest.approx(1900)


def test_savings_split_between_own_use_and_export():
    # 1000 kWh, half used at 0.30, half exported at 0.10
    assert annual_savings_eur(1000, 0.5, 0.30, 0.10) == pytest.approx(200)


def test_payback():
    assert payback_years(1000, 250) == pytest.approx(4)
    assert payback_years(1000, 0) == math.inf


def test_co2():
    assert co2_avoided_tonnes(10_000, 0.5) == pytest.approx(5)
