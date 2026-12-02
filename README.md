# solarkit

A tiny **software development kit (SDK)** for solar-energy calculations, made for teaching.

`solarkit` stores *methods*: general, tested, documented building blocks.
It does **not** know who uses it or why. A homeowner, an energy cooperative and a
municipality all use the same functions, each with their own numbers and questions.

> **SDK = methods. Your script = application.**
> The SDK never picks your prices, location or emission factor. You pass them in.

## Install

```bash
pip install git+https://github.com/repowerednl/solarkit.git
```

## What's inside

| Module | Function | What it calculates |
|---|---|---|
| `production` | `system_size_kwp(n_panels, panel_wp)` | Peak power of a system (kWp) |
| | `annual_yield_kwh(kwp, specific_yield, orientation_factor=1.0)` | Energy produced in one year (kWh) |
| | `lifetime_yield_kwh(first_year_kwh, years, degradation)` | Total energy over the lifetime, with panel degradation |
| `finance` | `annual_savings_eur(yield_kwh, self_consumption, buy_price, feed_in_price)` | Yearly value of the energy: own use × buy price + export × feed-in price |
| | `payback_years(investment_eur, savings_per_year_eur)` | Simple payback time |
| `climate` | `co2_avoided_tonnes(yield_kwh, emission_factor_kg_per_kwh)` | CO₂ avoided compared with grid electricity |

All functions are importable straight from the package:

```python
from solarkit import system_size_kwp, annual_yield_kwh

kwp = system_size_kwp(n_panels=10, panel_wp=430)   # 4.3
kwh = annual_yield_kwh(kwp, specific_yield=900)    # 3870.0
```

Need the details? Use `help()`:

```python
import solarkit
help(solarkit.annual_savings_eur)
```

Bad input raises a clear error instead of returning a wrong number:

```python
annual_yield_kwh(4.3, 900, orientation_factor=1.3)
# ValueError: orientation_factor must be between 0 and 1, got 1.3
```

## Development

```bash
git clone https://github.com/repowerednl/solarkit.git
cd solarkit
pip install -e ".[dev]"
pytest
```

## Project layout

```
solarkit/
├── pyproject.toml        package metadata: this is what makes it pip-installable
├── src/solarkit/         the methods
│   ├── production.py
│   ├── finance.py
│   └── climate.py
└── tests/                proof that the methods do what they promise
```
