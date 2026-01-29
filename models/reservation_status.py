class ReservationStatus:
    def __init__(self, status_id: int, status_name: str):
        self.status_id = status_id
        self.status_name = status_name

    def __str__(self):
        return f"ReservationStatus(status_id={self.status_id}, status_name={self.status_name})"