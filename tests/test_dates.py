from datetime import date

from timewindow import add_months, business_days_between


def test_add_months_keeps_day():
    assert add_months(date(2024, 1, 15), 1) == date(2024, 2, 15)
    assert add_months(date(2024, 11, 10), 3) == date(2025, 2, 10)
    assert add_months(date(2024, 3, 5), -3) == date(2023, 12, 5)


def test_business_days_until_weekend():
    # Monday 1 Jan 2024 to Saturday 6 Jan 2024
    assert business_days_between(date(2024, 1, 1), date(2024, 1, 6)) == 5


def test_business_days_empty_range():
    assert business_days_between(date(2024, 1, 5), date(2024, 1, 5)) == 0
    assert business_days_between(date(2024, 1, 8), date(2024, 1, 1)) == 0
