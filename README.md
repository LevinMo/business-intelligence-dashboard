# Sales Intelligence — Business Intelligence Dashboard

A reproducible, interactive sales analytics prototype for a fictional business. The goal is to turn transaction data into actionable business KPIs.

## What the project demonstrates

- Interactive HTML dashboard with year, region and category filters
- Revenue, contribution margin, customer and product analytics
- CSV export and a simple moving-average revenue forecast
- Reproducible synthetic data, SQLite queries and Power Query / DAX templates

## Technology

Python · SQL · SQLite · HTML/JavaScript · DAX and Power Query templates

## Quick start

Open [`dashboard.html`](business-intelligence-dashboard/dashboard.html) after downloading the repository, or regenerate it using Python 3.10+:

```bash
cd business-intelligence-dashboard
python generate_data.py
python build_dashboard.py
python -m unittest discover -s tests -v
```

## Project status and limitations

All sales data is synthetic. The forecast is a simple baseline, not a validated predictive model. The HTML demo is not a native Power BI report; Power BI templates require manual setup and validation.

## Learning roadmap

Build and validate a native Power BI report; add year-over-year comparisons and forecast backtesting.

This is an AI-assisted portfolio learning project. Planned extensions are not presented as completed personal contributions. See the [contribution notes](business-intelligence-dashboard/PORTFOLIO_NOTES.md) and [full technical documentation](business-intelligence-dashboard/README.md) for details.

## Explore the source

- [Project files](business-intelligence-dashboard/)
- [Technical README](business-intelligence-dashboard/README.md)
- [Automated tests](business-intelligence-dashboard/tests/)

[GitHub portfolio](https://github.com/LevinMo)
