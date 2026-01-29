from datetime import datetime

class Reservation:
    def __init__(self, reservation_id: int, client_id: int, espace_id: int, start_timestamp: datetime, end_timestamp: datetime, payment_type_id: int, taille_groupe: int = None, status_payment: bool = False):
        self.reservation_id = reservation_id
        self.client_id = client_id
        self.espace_id = espace_id
        self.start_timestamp = start_timestamp
        self.end_timestamp = end_timestamp
        self.payment_type_id = payment_type_id
        self.status_payment = status_payment
        self.taille_groupe = taille_groupe

    def __str__(self):
        return (f"Reservation(reservation_id={self.reservation_id}, client_id={self.client_id}, "
                f"espace_id={self.espace_id}, start_timestamp={self.start_timestamp}, end_timestamp={self.end_timestamp}, "
                f"payment_type_id={self.payment_type_id}, status_payment={self.status_payment}, taille_groupe={self.taille_groupe})")