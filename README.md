# Retail Sales Intelligence | End-to-End Data Analytics

An interactive retail analytics portfolio project that transforms 1,200 order records into actionable sales insights using Python, SQL, Excel and Streamlit.

## Business objective
Identify sales concentration, seasonal patterns, product performance, geographic opportunities and payment preferences through reproducible analysis and interactive reporting.

## Dashboard features
- Four dynamic KPIs: recorded sales, unique orders, units and average order value.
- Date, region, city, category, product and payment filters.
- Interactive monthly trends, category and regional comparisons, top products and cities, payment breakdowns.
- Filtered CSV export and full-dataset quality checks.
- Reproducible CSV, Excel and PNG reports; MySQL 8 queries; automated tests.

## Dataset and results
The supplied dataset contains 1,200 rows, 11 original columns, 16 cities, 13 products and four regions, covering January–December 2025. No missing values, duplicate rows or repeated order IDs were found.

| KPI | Value |
|---|---:|
| Recorded sales | 4,844,256 |
| Unique orders | 1,200 |
| Units sold | 2,419 |
| Average order value | 4,036.88 |

### Key insights and recommendations
- Furniture contributes 54.72% of sales: monitor inventory availability and concentration risk.
- Office Chair leads product sales at 1,098,650: investigate stock availability and demand before expanding inventory.
- October peaks at 539,227; August is lowest at 272,314: investigate promotions and availability before attributing causality or forecasting seasonality.
- West leads regions (1,450,507); Ahmedabad leads cities (484,070): compare demand and operating costs before expanding.
- UPI accounts for 48.36% of recorded sales: prioritize reliable payment processing and examine transaction counts separately.

![Monthly sales trend](charts/monthly_sales.png)

![Category sales](charts/sales_by_category.png)

## Architecture
`CSV → validation → pandas transformations → KPIs / aggregations → Streamlit / Plotly + Excel / CSV / Matplotlib reports`

## Repository structure
```text
retail-sales-analytics/
├── app.py                     # Streamlit dashboard
├── analytics.py               # Shared analytics and validation
├── analysis.py                # Reproducible batch reporting
├── data/retail_sales.csv      # Original supplied dataset
├── reports/                   # CSV, Excel and JSON outputs
├── charts/                    # Generated charts
├── sql/analysis_queries.sql   # MySQL 8 analysis
├── tests/test_analytics.py    # Automated tests
├── .streamlit/config.toml     # Dashboard theme
├── .github/workflows/ci.yml   # Continuous integration
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
└── README.md
```

## Run locally
Use Python 3.11. From the repository root:
```bash
python -m venv .venv
```
Activate on Windows PowerShell: `.venv\Scripts\Activate.ps1` (or use `.venv\Scripts\python.exe` directly). On macOS/Linux: `source .venv/bin/activate`.
```bash
python -m pip install -r requirements.txt
python analysis.py
python -m streamlit run app.py
```
Open the local URL printed by Streamlit (usually http://localhost:8501).

## Deploy to Streamlit Community Cloud
1. Push the repository to GitHub, including the data folder and requirements.txt.
2. Sign in at https://share.streamlit.io/ with GitHub.
3. Create an app from the repository, select branch `main` and main file `app.py`.
4. Select Python 3.11 if offered, then deploy. No API keys are needed.
5. After deployment succeeds, add your actual live app URL here.

## SQL and Excel
Import the source CSV into a MySQL 8 table called `retail_sales` with original column names and appropriate numeric/date types. Run `sql/analysis_queries.sql`. The batch script generates `reports/retail_analysis.xlsx` with order data, KPIs and dimension summaries.

## Tests
```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```
Tests cover KPI accuracy, data quality, aggregation reconciliation, filters and invalid schema handling.

## Data dictionary
| Field | Meaning |
|---|---|
| Order ID | Order identifier |
| Order Date | Recorded order date |
| Region, City | Geographic dimensions |
| Category, Product | Merchandise dimensions |
| Quantity | Units in the record |
| Unit Price | Recorded price per unit |
| Discount % | Percentage discount |
| Sales | Recorded sales amount |
| Payment Mode | Recorded payment method |

## Limitations and responsible use
Dataset origin, license, currency and business context were not supplied. Confirm permission to publish the data before making the repository public. Sales are preserved as recorded; all rows reconcile to quantity × unit price × (1 − discount/100) within 0.50 source units. Profit, margins, customer retention and causal effects cannot be established from this dataset. One year of data is insufficient to establish recurring seasonality. No production deployment or commercial outcome is claimed.

## Author
Vivek Vijaysingh Yadav— Data Analytics Portfolio
