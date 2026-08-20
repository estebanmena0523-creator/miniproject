from datetime import date, time
from typing import List
from.models import Reservation

class InMemoryReservationRepository:
    def __init__(self):
        self._reservations: List[Reservation] = []

    def save(self, reservation: Reservation):
        self._reservations.append(reservation)

    def exists(self, date: date, start_time: time) -> bool:
        return any(r.date == date and r.start_time == start_time for r in self._reservations)

    def clear(self):
        self._reservations.clear()

    def all(self):
        return self._reservations