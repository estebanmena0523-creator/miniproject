from.validators import validate
from.exceptions import DuplicateReservationError

class ReservationService:
    def __init__(self, repo, code_generator, today_provider):
        self.repo = repo
        self.code_generator = code_generator
        self.today_provider = today_provider

    def create(self, reservation):
        today = self.today_provider()
        validate(reservation, today) # RN-01 a RN-07

        # RN-08
        if self.repo.exists(reservation.date, reservation.start_time):
            raise DuplicateReservationError("Ya existe una reserva para esa fecha y hora")

        # RN-09 y RN-10
        reservation.status = "confirmed"
        reservation.confirmation_code = self.code_generator()

        self.repo.save(reservation)
        return reservation