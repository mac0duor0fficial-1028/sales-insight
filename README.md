# Sales Insights

> Weekly revenue and churn analysis for the retail business.

![CI](https://github.com)

## Business question
Which regions drive revenue growth, and which customers are at risk?

## Quick start
    git clone git@github.com:USER/sales-insights.git
    cd sales-insights
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    python -m src.clean data/sample/sales.csv

## Project structure
- src/          reusable Python code
- notebooks/    exploratory analysis (outputs cleared)
- sql/          warehouse queries
- data/         NOT committed; see data/README.md

## Data sources and dictionary
| Column | Type | Description |
| amount | float | Order value in KES |

## Results
Gradient boosting beat the baseline: RMSE 112 vs 148.

## License
MIT

