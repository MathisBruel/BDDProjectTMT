from models.client import Client
from enum import Enum

class ClientSorted(Enum): 
    ID_ASC = "id ASC"
    ID_DESC = "id DESC"
    NAME_ASC = "name ASC"
    NAME_DESC = "name DESC"
    SURNAME_ASC = "surname ASC"
    SURNAME_DESC = "surname DESC"
    EMAIL_ASC = "email ASC"
    EMAIL_DESC = "email DESC"
    PHONE_ASC = "phone ASC"
    PHONE_DESC = "phone DESC"
    ADDRESS_ASC = "address ASC"
    ADDRESS_DESC = "address DESC"
    CREATED_AT_ASC = "created_at ASC"
    CREATED_AT_DESC = "created_at DESC"

class ClientDAO:
    def __init__(self, db_connection):
        self.db_connection = db_connection

    def get_client_by_id(self, client_id: int) -> Client:
        cursor = self.db_connection.cursor()
        query = """
            SELECT id, name, surname, email, phone, address, created_at 
            FROM client 
            WHERE id = ?
        """
        cursor.execute(query, (client_id,))
        result = cursor.fetchone()
        if result:
            return Client(
                id=result['id'],
                name=result['name'],
                surname=result['surname'],
                email=result['email'],
                phone=result['phone'],
                address=result['address'],
                created_at=result['created_at']
            )
        return None
    
    def get_all_clients(self, limit: int = None) -> list[Client]:
        cursor = self.db_connection.cursor()
        query = "SELECT id, name, surname, email, phone, address, created_at FROM client"
        if limit is not None:
            query += f" LIMIT ?"
            cursor.execute(query, (limit,))
        else:
            cursor.execute(query)
        results = cursor.fetchall()
        clients = []
        for row in results:
            clients.append(Client(
                id=row['id'],
                name=row['name'],
                surname=row['surname'],
                email=row['email'],
                phone=row['phone'],
                address=row['address'],
                created_at=row['created_at']
            ))
        return clients

    def get_all_clients_sorted(self, sort_by: ClientSorted, limit: int = None, offset: int = 0) -> list[Client]:
        cursor = self.db_connection.cursor()
        query = f"""
            SELECT id, name, surname, email, phone, address, created_at 
            FROM client 
            ORDER BY {sort_by.value}
        """
        if limit is not None:
            query += f" LIMIT ? OFFSET ?"
            cursor.execute(query, (limit, offset))
        else:
            cursor.execute(query)
        results = cursor.fetchall()
        clients = []
        for row in results:
            clients.append(Client(
                id=row['id'],
                name=row['name'],
                surname=row['surname'],
                email=row['email'],
                phone=row['phone'],
                address=row['address'],
                created_at=row['created_at']
            ))
        return clients
    
    def count_all_clients(self) -> int:
        cursor = self.db_connection.cursor()
        query = "SELECT COUNT(*) as total FROM client"
        cursor.execute(query)
        result = cursor.fetchone()
        return result['total'] if result else 0
    
    def add_client(self, name: str, surname: str, email: str, phone: str, address: str) -> int:
        cursor = self.db_connection.cursor()
        query = """
            INSERT INTO client (name, surname, email, phone, address)
            VALUES (?, ?, ?, ?, ?)
        """
        cursor.execute(query, (name, surname, email, phone, address))
        self.db_connection.commit()
        return cursor.lastrowid
        
    def update_client(self, client_id: int, name: str, surname: str, email: str, phone: str, address: str) -> None:
        cursor = self.db_connection.cursor()
        query = """
            UPDATE client
            SET name = ?, surname = ?, email = ?, phone = ?, address = ?
            WHERE id = ?
        """
        cursor.execute(query, (name, surname, email, phone, address, client_id))
        self.db_connection.commit()

    def delete_client(self, client_id: int) -> None:
        cursor = self.db_connection.cursor()
        query = "DELETE FROM client WHERE id = ?"
        cursor.execute(query, (client_id,))
        self.db_connection.commit()
