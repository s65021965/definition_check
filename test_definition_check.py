import io
import pytest
from definition_check import compare, load_orders

A, D = "All orders", "Delivered only"


def test_known_answers():
    df = load_orders("sample_orders.csv")
    nov = compare(df, "2026-11")
    assert (nov.loc["Total sales", A], nov.loc["Total sales", D]) == (5000, 1500)
    assert nov.loc["Total sales", "Spread"] == 3500
    t = compare(df)
    assert (t.loc["Average order value", A], t.loc["Average order value", D]) == (937.5, 666.67)
    assert (t.loc["Repeat customers", A], t.loc["Repeat customers", D]) == (3, 2)
    assert (t.loc["Top customer", A], t.loc["Top customer", D]) == ("Asha", "Ravi")


def test_missing_column():
    with pytest.raises(ValueError, match="Missing columns"):
        load_orders(io.StringIO("order_id,amount\n1,10"))


def test_app_runs_on_sample():
    from streamlit.testing.v1 import AppTest
    app = AppTest.from_file("app.py").run(timeout=30)
    assert not app.exception
    app.selectbox[0].select("2026-11").run()
    assert "Total sales (2026-11, delivered only): 1,500" in app.code[0].value
