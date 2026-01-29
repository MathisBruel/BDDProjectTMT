from multiprocessing.connection import Client


class ClientDAO:
    def __init__(self, db_connection):
        self.db_connection = db_connection

    def get_client_by_id(self, client_id) -> Client:
        cursor = self.db_connection.cursor()
        query = "SELECT client_id, name, surname, email, phone, address FROM clients WHERE client_id = %s"
        cursor.execute(query, (client_id,))
        result = cursor.fetchone()
        if result:
            return Client(*result)
        return None