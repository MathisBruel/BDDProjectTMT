class Reservation:
    def __init__(self, id: int, client_id: int, espace_id: int, timestamp_start: str, timestamp_end: str, payment_type_id: int, size_group: int, status_payment: bool = False):
        self.id = id
        self.client_id = client_id
        self.espace_id = espace_id
        self.timestamp_start = timestamp_start
        self.timestamp_end = timestamp_end
        self.payment_type_id = payment_type_id
        self.status_payment = status_payment
        self.size_group = size_group

    def __str__(self):
        return (f"Reservation(id={self.id}, client_id={self.client_id}, "
                f"espace_id={self.espace_id}, timestamp_start={self.timestamp_start}, timestamp_end={self.timestamp_end}, "
                f"payment_type_id={self.payment_type_id}, status_payment={self.status_payment}, size_group={self.size_group})")