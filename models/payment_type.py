class PaymentType:
    def __init__(self, type_id: int, type_name: str):
        self.type_id = type_id
        self.type_name = type_name

    def __str__(self):
        return f"PaymentType(type_id={self.type_id}, type_name={self.type_name})"