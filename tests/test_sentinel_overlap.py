from datetime import date

from roombook.reservations import BookingConflictError, Calendar


def test_overlapping_booking_is_rejected():
    cal = Calendar()
    cal.add_booking("A", 12, date(2024, 11, 14), date(2024, 11, 18))
    rejected = False
    try:
        cal.add_booking("B", 12, date(2024, 11, 12), date(2024, 11, 16))
    except BookingConflictError:
        rejected = True
    assert rejected, "overlapping booking was accepted"
    assert len(cal.bookings(12)) == 1
