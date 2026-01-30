class Espace:
    def __init__(self, id: int, name: str, espace_type_id: int, capacity: int, location: str, description: str, available: bool = True, price_per_hour: float = 0.0):
        self.id = id
        self.name = name
        self.espace_type_id = espace_type_id
        self.capacity = capacity
        self.location = location
        self.available = available
        self.description = description
        self.price_per_hour = price_per_hour

    def __str__(self):
        return f"Espace(id={self.id}, name={self.name}, espace_type_id={self.espace_type_id}, capacity={self.capacity}, location={self.location}, available={self.available}, description={self.description}, price_per_hour={self.price_per_hour})"