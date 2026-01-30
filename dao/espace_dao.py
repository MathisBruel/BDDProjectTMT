

from enum import Enum
from models.espace import Espace

class EspaceSorted(Enum):
    ALPHABETICAL_ASC = "name ASC"
    ALPHABETICAL_DESC = "name DESC"
    CAPACITY_ASC = "capacity ASC"
    CAPACITY_DESC = "capacity DESC"
    AVAILABILITY_ASC = "availability ASC"
    AVAILABILITY_DESC = "availability DESC"
    POPULARITY_ASC = "popularity ASC"
    POPULARITY_DESC = "popularity DESC"


class EspaceDAO:
    def __init__(self, db_connection):
        self.db_connection = db_connection
    
    def get_all_espaces(self, limit: int = None) -> list[Espace]:
        cursor = self.db_connection.cursor()
        query = "SELECT espace_id, name, espace_type_id, capacity, location, description, availability FROM espaces"
        if limit is not None:
            query += " LIMIT %s" % limit
        cursor.execute(query)
        results = cursor.fetchall()
        espaces = []
        
        for row in results:
            espaces.append(Espace(*row))
        return espaces
    
    def get_all_espaces_sorted(self, sort_by: EspaceSorted, limit: int = None) -> list[Espace]:
        cursor = self.db_connection.cursor()
        
        if sort_by in [EspaceSorted.POPULARITY_ASC, EspaceSorted.POPULARITY_DESC]:
             query = f"""
                SELECT e.id, e.name, e.espace_type_id, e.capacity, e.location, e.description, e.available as availability, COUNT(r.id) as popularity 
                FROM espace e 
                LEFT JOIN reservation r ON e.id = r.espace_id 
                GROUP BY e.id 
                ORDER BY {sort_by.value}
            """
        else:
            query = f"SELECT id, name, espace_type_id, capacity, location, description, available as availability FROM espace ORDER BY {sort_by.value}"
            
        if limit is not None:
            query += " LIMIT %s" % limit
        cursor.execute(query)
        results = cursor.fetchall()
        espaces = []
        for row in results:
            espaces.append(Espace(*row[:7]))
        return espaces
    
    def get_espace_by_id(self, espace_id: int) -> Espace:
        cursor = self.db_connection.cursor()
        query = "SELECT espace_id, name, espace_type_id, capacity, location, description, availability FROM espaces WHERE espace_id = %s"
        cursor.execute(query, (espace_id,))
        result = cursor.fetchone()
        if result:
            return Espace(*result)
        return None
    
    def add_espace(self, espace: Espace) -> None:
        cursor = self.db_connection.cursor()
        query = """
        INSERT INTO espaces (name, espace_type_id, capacity, location, description, availability)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (espace.name, espace.espace_type_id, espace.capacity, espace.location, espace.description, espace.availability))
        self.db_connection.commit()
    
    def update_espace_availability(self, espace_id: int, availability: bool) -> None:
        cursor = self.db_connection.cursor()
        query = "UPDATE espaces SET availability = %s WHERE espace_id = %s"
        cursor.execute(query, (availability, espace_id))
        self.db_connection.commit()
    
    def update_espace(self, espace: Espace) -> None:
        cursor = self.db_connection.cursor()
        query = """
        UPDATE espaces
        SET name = %s, espace_type_id = %s, capacity = %s, location = %s, description = %s, availability = %s
        WHERE espace_id = %s
        """
        cursor.execute(query, (espace.name, espace.espace_type_id, espace.capacity, espace.location, espace.description, espace.availability, espace.espace_id))
        self.db_connection.commit()

    def delete_espace(self, espace_id: int) -> None:
        cursor = self.db_connection.cursor()
        query = "DELETE FROM espaces WHERE espace_id = %s"
        cursor.execute(query, (espace_id,))
        self.db_connection.commit()

    def get_espaces_by_type(self, espace_type_id: int) -> list[Espace]:
        cursor = self.db_connection.cursor()
        query = "SELECT espace_id, name, espace_type_id, capacity, location, description, availability FROM espaces WHERE espace_type_id = %s"
        cursor.execute(query, (espace_type_id,))
        results = cursor.fetchall()
        espaces = []
        for row in results:
            espaces.append(Espace(*row))
        return espaces
    
