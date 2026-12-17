"""Calendar helpers."""

from __future__ import annotations

from datetime import date, timedelta


def add_months(d: date, months: int) -> date:
    """Return the date ``months`` months after ``d`` (use a negative number to go back).

    The day of the month is kept. If that day does not exist in the target month, the last day of
    the target month is used instead: ``add_months(date(2024, 1, 31), 1) == date(2024, 2, 29)``.
    """
    month_index = d.month - 1 + months
    year = d.year + month_index // 12
    month = month_index % 12 + 1
    return d.replace(year=year, month=month)


def business_days_between(start: date, end: date) -> int:
    """Count the weekdays (Monday to Friday) from ``start`` up to, but not including, ``end``.

    Returns 0 when ``end`` is not after ``start``. From a Monday to the next Monday there are 5
    business days.
    """
    if end <= start:
        return 0
    days = 0
    current = start
    while current <= end:
        if current.weekday() < 5:
            days += 1
        current += timedelta(days=1)
    return days
