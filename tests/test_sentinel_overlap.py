from datetime import date

from roombook.reservations import BookingConflictError, Calendar


def test_overlapping_booking_starting_earlier_is_refused():
    cal = Calendar()
    cal.add_booking("a", 1, date(2024, 11, 14), date(2024, 11, 18))
    refused = False
    try:
        cal.add_booking("b", 1, date(2024, 11, 12), date(2024, 11, 16))
    except BookingConflictError:
        refused = True
    assert refused, "overlapping booking was accepted"
    assert len(cal.bookings(1)) == 1
