from datetime import datetime, time, date
from.exceptions import ValidationError

ALLOWED_SERVICES = {"asesoria", "soporte", "demostracion"}
ALLOWED_DURATIONS = {30, 60}
OPENING_TIME = time(8, 0)
CLOSING_TIME = time(17, 0)

def validate(reservation, today: date):
    # RN-01
    name = reservation.customer_name.strip()
    if len(name) < 3:
        raise ValidationError("El nombre debe tener mínimo 3 caracteres")

    # RN-02
    if reservation.service not in ALLOWED_SERVICES:
        raise ValidationError("Servicio no permitido")

    # RN-03
    if reservation.duration not in ALLOWED_DURATIONS:
        raise ValidationError("La duración permitida es 30 o 60 minutos")

    # RN-04
    if reservation.date < today:
        raise ValidationError("No se puede crear reserva en fecha anterior")

    # RN-05
    if reservation.date.weekday() >= 5: # 5=sab, 6=dom
        raise ValidationError("Solo se permiten reservas de lunes a viernes")

    # RN-06 y RN-07
    start = reservation.start_time
    end_hour = (start.hour * 60 + start.minute + reservation.duration)
    end = time(end_hour // 60, end_hour % 60)

    if start < OPENING_TIME:
        raise ValidationError("El horario inicia a las 08:00")
    if end > CLOSING_TIME:
        raise ValidationError("La reserva debe finalizar máximo a las 17:00")