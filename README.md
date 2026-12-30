# Definition Check

Upload an orders CSV and see how each metric changes between **all orders** and
**delivered only**, so no number is reported without its definition.

## Why
In the sample data, November sales are 5,000 counting all orders and 1,500 counting
delivered orders only. The gap between the two is the *spread*.

## Run it
    pip install -r requirements.txt
    streamlit run app.py
Run the tests with `python -m pytest`.

## Input
CSV columns: `order_id, customer, order_date (YYYY-MM-DD), amount, cost, status`.
One row per order. Delivered orders have status `delivered`.

## Limits
- Compares two definitions only.
- Column names are fixed, and one currency is assumed.
- Sales means the sum of `amount`; profit is not calculated yet.
- Metric-definition (semantic) layers already exist. This is a light check for people with just a CSV.

## AI use
Built with help from Claude.
