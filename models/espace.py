
class Espace:
    def __init__(self, espace_id: int, name: str, espace_type_id: int, capacity: int, location: str, description: str, availability: bool = True):
        self.espace_id = espace_id
        self.name = name
        self.espace_type_id = espace_type_id
        self.capacity = capacity
        self.location = location
        self.availability = availability
        self.description = description

    def __str__(self):
        return f"Espace(espace_id={self.espace_id}, name={self.name}, espace_type_id={self.espace_type_id}, capacity={self.capacity}, location={self.location}, availability={self.availability}, description={self.description})"