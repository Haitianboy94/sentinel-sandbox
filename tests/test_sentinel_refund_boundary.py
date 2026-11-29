from datetime import datetime, timedelta
from decimal import Decimal

from roombook.pricing import refund_amount


def test_refund_is_full_at_exactly_48_hours():
    check_in = datetime(2024, 6, 10, 15, 0)
    cancelled = check_in - timedelta(hours=48)
    assert refund_amount(Decimal("200"), cancelled, check_in) == Decimal("200.00")
