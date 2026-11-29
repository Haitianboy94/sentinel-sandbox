from datetime import date

from roombook.pricing import nights_between


def test_nights_between_counts_nights_not_days_inclusive():
    assert nights_between(date(2024, 1, 10), date(2024, 1, 13)) == 3
    assert nights_between(date(2024, 1, 10), date(2024, 1, 12)) == 2
