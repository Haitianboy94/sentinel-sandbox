from datetime import date

from roombook.pricing import nights_between


def test_nights_between_counts_nights_not_days_inclusive():
    assert nights_between(date(2025, 1, 10), date(2025, 1, 13)) == 3
    assert nights_between(date(2025, 1, 20), date(2025, 1, 22)) == 2
