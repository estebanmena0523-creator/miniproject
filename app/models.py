from dataclasses import dataclass
from datetime import date, time

@dataclass
class Reservation:
    customer_name: str
    service: str
    date: date
    start_time: time
    duration: int
    status: str = "confirmed"
    confirmation_code: str = ""