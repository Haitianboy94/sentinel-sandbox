from datetime import date

from roombook.reservations import BookingConflictError, Calendar


def test_booking_overlapping_start_of_existing_stay_is_refused():
    cal = Calendar()
    cal.add_booking("Ann", 12, date(2024, 11, 14), date(2024, 11, 18))
    refused = False
    try:
        cal.add_booking("Bob", 12, date(2024, 11, 12), date(2024, 11, 16))
    except BookingConflictError:
        refused = True
    assert refused, "overlapping booking was accepted"
