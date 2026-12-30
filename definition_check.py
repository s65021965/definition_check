"""Show how business metrics change with the definition of a sale."""
import pandas as pd

COLUMNS = ["order_id", "customer", "order_date", "amount", "cost", "status"]
DEFINITIONS = ["All orders", "Delivered only"]


def load_orders(source):
    """Read an orders CSV and reject data that would give wrong numbers."""
    df = pd.read_csv(source)
    missing = [c for c in COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {', '.join(missing)}")
    if df.empty:
        raise ValueError("The file has no orders.")
    if df[COLUMNS].isna().any().any():
        raise ValueError("Some required cells are empty.")
    if df["order_id"].duplicated().any():
        raise ValueError("order_id has duplicates.")
    df["order_date"] = pd.to_datetime(df["order_date"], format="%Y-%m-%d")
    df["amount"] = pd.to_numeric(df["amount"])
    df["cost"] = pd.to_numeric(df["cost"])
    df["status"] = df["status"].astype(str).str.strip().str.lower()
    return df


def metrics(df):
    """Metrics for one set of orders."""
    if df.empty:
        return {"Total sales": 0, "Average order value": None,
                "Repeat customers": 0, "Top customer": None}
    by_customer = df.groupby("customer")["amount"].sum()
    leaders = sorted(by_customer[by_customer == by_customer.max()].index)
    return {
        "Total sales": float(df["amount"].sum()),
        "Average order value": round(float(df["amount"].mean()), 2),
        "Repeat customers": int((df["customer"].value_counts() > 1).sum()),
        "Top customer": ", ".join(leaders),
    }


def compare(df, month=None):
    """Side-by-side table. month is 'YYYY-MM', or None for all data."""
    if month:
        df = df[df["order_date"].dt.strftime("%Y-%m") == month]
    results = [metrics(df), metrics(df[df["status"] == "delivered"])]
    rows = []
    for name in results[0]:
        a, b = results[0][name], results[1][name]
        numeric = isinstance(a, (int, float)) and isinstance(b, (int, float))
        rows.append({"Metric": name, DEFINITIONS[0]: a, DEFINITIONS[1]: b,
                     "Spread": round(abs(a - b), 2) if numeric else None,
                     "Differs": a != b})
    return pd.DataFrame(rows, dtype=object).set_index("Metric")
