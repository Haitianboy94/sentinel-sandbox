from datetime import date

from roombook.reservations import Calendar


def test_overlapping_booking_same_room_is_refused():
    cal = Calendar()
    cal.add_booking("A", 12, date(2024, 11, 14), date(2024, 11, 18))
    assert not cal.is_free(12, date(2024, 11, 12), date(2024, 11, 16))
