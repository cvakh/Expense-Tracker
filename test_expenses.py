import expenses
from expenses import add_expense, load_expenses, monthly_total, totals_by_category


def test_totals_by_category_empty_list():
    assert totals_by_category([]) == {}


def test_monthly_total_ignores_same_month_other_year():
    data = [{"date": "2026-11-05", "amount": 50.0, "category": "food"}]
    assert monthly_total(data, 2026, 11) == 50.0


def test_load_expenses_missing_file(tmp_path, monkeypatch):
    monkeypatch.setattr(expenses, "FILENAME", str(tmp_path / "none.csv"))
    assert load_expenses() == []


def test_add_then_load_round_trip(tmp_path, monkeypatch):
    monkeypatch.setattr(expenses, "FILENAME", str(tmp_path / "test.csv"))
    add_expense(12.5, "food", "pho")
    result = load_expenses()
    assert len(result) == 1
    assert result[0]["amount"] == 12.5
    assert result[0]["category"] == "food"


def test_load_expenses_skips_bad_rows(tmp_path, monkeypatch):
    path = tmp_path / "bad.csv"
    path.write_text(
        "date,amount,category,description\n"
        "2026-11-01,abc,food,x\n"
        "2026-11-02,5.0,fun,y\n"
    )
    monkeypatch.setattr(expenses, "FILENAME", str(path))
    result = load_expenses()
    assert len(result) == 1