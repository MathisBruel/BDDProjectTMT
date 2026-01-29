class EspaceType:
    def __init__(self, type_id: int, name: str, description: str):
        self.type_id = type_id
        self.name = name
        self.description = description
    
    def __str__(self):
        return f"EspaceType(type_id={self.type_id}, name={self.name}, description={self.description})"