from datetime import date

import pytest

from roombook.reservations import BookingConflictError, Calendar


def test_booking_overlapping_start_of_existing_stay_is_refused():
    cal = Calendar()
    cal.add_booking("a", 12, date(2024, 11, 14), date(2024, 11, 18))
    assert cal.is_free(12, date(2024, 11, 12), date(2024, 11, 16)) is False
    with pytest.raises(BookingConflictError):
        cal.add_booking("b", 12, date(2024, 11, 12), date(2024, 11, 16))
