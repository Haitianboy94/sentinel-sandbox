from datetime import date

import pytest

from roombook.reservations import BookingConflictError, Calendar


def test_overlap_starting_before_existing_stay_is_rejected():
    cal = Calendar()
    cal.add_booking("Ann", 12, date(2024, 11, 14), date(2024, 11, 18))
    assert not cal.is_free(12, date(2024, 11, 12), date(2024, 11, 16))
    with pytest.raises(BookingConflictError):
        cal.add_booking("Bob", 12, date(2024, 11, 12), date(2024, 11, 16))
    assert len(cal.bookings(12)) == 1
