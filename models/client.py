from datetime import datetime

class Client:
    def __init__(self, client_id: int, name: str, surname: str, email: str, phone: str, address: str, created_at: datetime):
        self.client_id = client_id    
        self.name = name
        self.surname = surname
        self.email = email
        self.phone = phone
        self.address = address
        self.created_at = created_at or datetime.now()
    
    def __str__(self):
        return f"Client(client_id={self.client_id}, name={self.name}, surname={self.surname}, email={self.email}, phone={self.phone}, address={self.address}, created_at={self.created_at})"