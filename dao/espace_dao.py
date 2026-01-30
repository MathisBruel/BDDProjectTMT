from enum import Enum
from models.espace import Espace
from models.espace_type import EspaceType

class EspaceSorted(Enum):
    ID_ASC = "id ASC"
    ID_DESC = "id DESC"
    ALPHABETICAL_ASC = "name ASC"
    ALPHABETICAL_DESC = "name DESC"
    TYPE_ASC = "et.name ASC"
    TYPE_DESC = "et.name DESC"
    CAPACITY_ASC = "capacity ASC"
    CAPACITY_DESC = "capacity DESC"
    LOCATION_ASC = "location ASC"
    LOCATION_DESC = "location DESC"
    AVAILABILITY_ASC = "available ASC"
    AVAILABILITY_DESC = "available DESC"
    PRICE_ASC = "price_per_hour ASC"
    PRICE_DESC = "price_per_hour DESC"
    POPULARITY_ASC = "popularity ASC"
    POPULARITY_DESC = "popularity DESC"


class EspaceDAO:
    def __init__(self, db_connection):
        self.db_connection = db_connection
    
    def get_all_espaces(self, limit: int = None) -> list[Espace]:
        cursor = self.db_connection.cursor()
        query = "SELECT id, name, espace_type_id, capacity, location, description, available, price_per_hour FROM espace"
        if limit is not None:
            query += f" LIMIT ?"
            cursor.execute(query, (limit,))
        else:
            cursor.execute(query)
        results = cursor.fetchall()
        espaces = []
        
        for row in results:
            espaces.append(Espace(
                id=row['id'],
                name=row['name'],
                espace_type_id=row['espace_type_id'],
                capacity=row['capacity'],
                location=row['location'],
                description=row['description'] or "",
                available=bool(row['available']),
                price_per_hour=float(row['price_per_hour'])
            ))
        return espaces
    
    def get_all_espaces_sorted(self, sort_by: EspaceSorted, limit: int = None, offset: int = 0) -> list[Espace]:
        cursor = self.db_connection.cursor()
        
        if sort_by in [EspaceSorted.POPULARITY_ASC, EspaceSorted.POPULARITY_DESC]:
             query = f"""
                SELECT e.id, e.name, e.espace_type_id, e.capacity, e.location, e.description, e.available, e.price_per_hour, COUNT(r.id) as popularity 
                FROM espace e 
                LEFT JOIN reservation r ON e.id = r.espace_id 
                GROUP BY e.id 
                ORDER BY {sort_by.value}
            """
        elif sort_by in [EspaceSorted.TYPE_ASC, EspaceSorted.TYPE_DESC]:
            query = f"""
                SELECT e.id, e.name, e.espace_type_id, e.capacity, e.location, e.description, e.available, e.price_per_hour
                FROM espace e
                JOIN espace_type et ON e.espace_type_id = et.id
                ORDER BY {sort_by.value}
            """
        else:
            query = f"SELECT id, name, espace_type_id, capacity, location, description, available, price_per_hour FROM espace ORDER BY {sort_by.value}"
            
        if limit is not None:
            query += f" LIMIT ? OFFSET ?"
            cursor.execute(query, (limit, offset))
        else:
            cursor.execute(query)
        results = cursor.fetchall()
        espaces = []
        for row in results:
            espaces.append(Espace(
                id=row['id'],
                name=row['name'],
                espace_type_id=row['espace_type_id'],
                capacity=row['capacity'],
                location=row['location'],
                description=row['description'] or "",
                available=bool(row['available']),
                price_per_hour=float(row['price_per_hour'])
            ))
        return espaces
    
    def get_espace_by_id(self, espace_id: int) -> Espace:
        cursor = self.db_connection.cursor()
        query = """
            SELECT id, name, espace_type_id, capacity, location, description, available, price_per_hour
            FROM espace
            WHERE id = ?
        """
        cursor.execute(query, (espace_id,))
        result = cursor.fetchone()
        if result:
            return Espace(
                id=result['id'],
                name=result['name'],
                espace_type_id=result['espace_type_id'],
                capacity=result['capacity'],
                location=result['location'],
                description=result['description'] or "",
                available=bool(result['available']),
                price_per_hour=float(result['price_per_hour'])
            )
        return None
    
    def add_espace(self, name: str, espace_type_id: int, capacity: int, location: str, description: str, available: bool, price_per_hour: float) -> int:
        cursor = self.db_connection.cursor()
        query = """
            INSERT INTO espace (name, espace_type_id, capacity, location, description, available, price_per_hour)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        cursor.execute(query, (name, espace_type_id, capacity, location, description, available, price_per_hour))
        self.db_connection.commit()
        return cursor.lastrowid
    
    def update_espace(self, espace_id: int, name: str, espace_type_id: int, capacity: int, location: str, description: str, available: bool, price_per_hour: float) -> None:
        cursor = self.db_connection.cursor()
        query = """
            UPDATE espace
            SET name = ?, espace_type_id = ?, capacity = ?, location = ?, description = ?, available = ?, price_per_hour = ?
            WHERE id = ?
        """
        cursor.execute(query, (name, espace_type_id, capacity, location, description, available, price_per_hour, espace_id))
        self.db_connection.commit()
    
    def delete_espace(self, espace_id: int) -> None:
        cursor = self.db_connection.cursor()
        query = "DELETE FROM espace WHERE id = ?"
        cursor.execute(query, (espace_id,))
        self.db_connection.commit()
    
    def get_all_espace_types(self) -> list[EspaceType]:
        cursor = self.db_connection.cursor()
        query = "SELECT id, name FROM espace_type ORDER BY id"
        cursor.execute(query)
        results = cursor.fetchall()
        types = []
        for row in results:
            types.append(EspaceType(type_id=row['id'], name=row['name']))
        return types
    
    def count_all_espaces(self) -> int:
        cursor = self.db_connection.cursor()
        query = "SELECT COUNT(*) as total FROM espace"
        cursor.execute(query)
        result = cursor.fetchone()
        return result['total'] if result else 0
