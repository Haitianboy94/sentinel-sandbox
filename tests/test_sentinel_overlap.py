from datetime import date

from roombook.reservations import Calendar


def test_overlapping_booking_starting_earlier_is_rejected():
    cal = Calendar()
    cal.add_booking("a", 12, date(2024, 11, 14), date(2024, 11, 18))
    assert cal.is_free(12, date(2024, 11, 12), date(2024, 11, 16)) is False
    assert len(cal.bookings(12)) == 1
