class EspaceType:
    def __init__(self, type_id: int, name: str):
        self.type_id = type_id
        self.name = name
    
    def __str__(self):
        return f"EspaceType(type_id={self.type_id}, name={self.name})"