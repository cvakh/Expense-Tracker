from expenses import monthly_total, totals_by_category

SAMPLE = [
    {"date": "2026-11-05", "amount": 10.0, "category": "food"},
    {"date": "2026-11-20", "amount": 5.0, "category": "fun"},
    {"date": "2026-10-30", "amount": 99.0, "category": "food"},
]


def test_monthly_total_only_counts_that_month():
    assert monthly_total(SAMPLE, 2026, 11) == 15.0


def test_monthly_total_empty_month_is_zero():
    assert monthly_total(SAMPLE, 2026, 1) == 0.0


def test_totals_by_category_groups_amounts():
    assert totals_by_category(SAMPLE) == {"food": 109.0, "fun": 5.0}