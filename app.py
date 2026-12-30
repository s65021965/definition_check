import streamlit as st
from definition_check import DEFINITIONS, compare, load_orders

st.set_page_config(page_title="Definition Check")
st.title("Definition Check")
st.write("See how your numbers change with the definition, before you report them.")

upload = st.file_uploader(
    "Orders CSV (order_id, customer, order_date, amount, cost, status)", type="csv")
if upload is None:
    st.info("Showing made-up sample data. Upload your own CSV to replace it.")

try:
    df = load_orders(upload if upload is not None else "sample_orders.csv")
except ValueError as error:
    st.error(f"Could not read the file. {error}")
    st.stop()

months = sorted(df["order_date"].dt.strftime("%Y-%m").unique())
choice = st.selectbox("Period", ["All data"] + months)
period = None if choice == "All data" else choice
table = compare(df, period)

def show(value):
    if value is None:
        return "n/a"
    return f"{value:,.2f}".removesuffix(".00") if isinstance(value, float) else str(value)

st.table(table[DEFINITIONS + ["Spread"]].map(show))

changed = table[table["Differs"].astype(bool)]
if changed.empty:
    st.success("Both definitions give the same results for this period.")
else:
    st.warning(f"{len(changed)} metric(s) change with the definition. Agree on one first.")

st.subheader("Copy a number with its definition")
definition = st.radio("Definition you are reporting", DEFINITIONS, index=1)
lines = [f"{name} ({choice}, {definition.lower()}): {show(table.loc[name, definition])}"
         for name in table.index]
st.code("\n".join(lines), language=None)
