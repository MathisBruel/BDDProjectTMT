from models.client import Client
from enum import Enum

class ClientSorted(Enum): 
    SURNAME_ASC = "surname ASC"
    SURNAME_DESC = "surname DESC"
    CREATED_AT_ASC = "created_at ASC"
    CREATED_AT_DESC = "created_at DESC"

class ClientDAO:
    def __init__(self, db_connection):
        self.db_connection = db_connection

    def get_client_by_id(self, client_id) -> Client:
        cursor = self.db_connection.cursor()
        query = "SELECT client_id, name, surname, email, phone, address, created_at FROM clients WHERE client_id = %s"
        cursor.execute(query, (client_id,))
        result = cursor.fetchone()
        if result:
            return Client(*result)
        return None
    
    def get_all_clients(self, limit: int = None) -> list[Client]:
        cursor = self.db_connection.cursor()
        query = "SELECT client_id, name, surname, email, phone, address, created_at FROM clients"
        if limit is not None:
            query += " LIMIT %s" % limit
        cursor.execute(query)
        results = cursor.fetchall()
        client = []
        for row in results:
            client.append(Client(*row))
        return client

    def get_all_clients_sorted(self, sort_by: ClientSorted, limit: int = None) -> list[Client]:
        cursor = self.db_connection.cursor()
        query = f"SELECT client_id, name, surname, email, phone, address, created_at FROM clients ORDER BY {sort_by.value}"
        if limit is not None:
            query += " LIMIT %s" % limit
        cursor.execute(query)
        results = cursor.fetchall()
        client = []
        for row in results:
            client.append(Client(*row))
        return client
    
    def add_client(self, client: Client) -> None:
        cursor = self.db_connection.cursor()
        cursor.execute("""
        INSERT INTO clients (name, surname, email, phone, address)
        VALUES (%s, %s, %s, %s, %s)
        """, (client.name, client.surname, client.email, client.phone, client.address))
        self.db_connection.commit()
        
    def update_client(self, client: Client) -> None:
        cursor = self.db_connection.cursor()
        cursor.execute("""
        UPDATE clients
        SET name = %s, surname = %s, email = %s, phone = %s, address = %s
        WHERE client_id = %s
        """, (client.name, client.surname, client.email, client.phone, client.address, client.client_id))
        self.db_connection.commit()

    def delete_client(self, client_id: int) -> None:
        cursor = self.db_connection.cursor()
        cursor.execute("DELETE FROM clients WHERE client_id = %s", (client_id,))
        self.db_connection.commit()