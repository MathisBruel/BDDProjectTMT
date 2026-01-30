

from enum import Enum
from models.reservation import Reservation
from models.reservation_status import ReservationStatus

class ReservationSorted(Enum):
    START_TIMESTAMP_ASC = "start_timestamp ASC"
    START_TIMESTAMP_DESC = "start_timestamp DESC"
    END_TIMESTAMP_ASC = "end_timestamp ASC"
    END_TIMESTAMP_DESC = "end_timestamp DESC"
    PAYMENT_STATUS_ASC = "status_payment ASC"
    PAYMENT_STATUS_DESC = "status_payment DESC"

class ReservationDAO:
    def __init__(self, db_connection):
        self.db_connection = db_connection
    
    def get_all_reservations(self, limit: int = None) -> list[Reservation]:
        cursor = self.db_connection.cursor()
        query = "SELECT reservation_id, client_id, espace_id, start_timestamp, end_timestamp, payment_type_id, taille_groupe, status_payment FROM reservations"
        if limit is not None:
            query += " LIMIT %s" % limit
        cursor.execute(query)
        results = cursor.fetchall()
        reservations = []
        
        for row in results:
            reservations.append(Reservation(*row))
        return reservations
    
    def get_all_reservations_sorted(self, sort_by: ReservationSorted, limit: int = None) -> list[Reservation]:
        cursor = self.db_connection.cursor()
        query = f"SELECT reservation_id, client_id, espace_id, start_timestamp, end_timestamp, payment_type_id, taille_groupe, status_payment FROM reservations ORDER BY {sort_by.value}"
        if limit is not None:
            query += " LIMIT %s" % limit
        cursor.execute(query)
        results = cursor.fetchall()
        reservations = []
        for row in results:
            reservations.append(Reservation(*row))
        return reservations
    
    def get_reservation_by_id(self, reservation_id: int) -> Reservation:
        cursor = self.db_connection.cursor()
        query = "SELECT reservation_id, client_id, espace_id, start_timestamp, end_timestamp, payment_type_id, taille_groupe, status_payment FROM reservations WHERE reservation_id = %s"
        cursor.execute(query, (reservation_id,))
        result = cursor.fetchone()
        if result:
            return Reservation(*result)
        return None
    
    def get_reservations_by_client(self, client_id: int, limit: int = None) -> list[Reservation]:
        cursor = self.db_connection.cursor()
        query = "SELECT reservation_id, client_id, espace_id, start_timestamp, end_timestamp, payment_type_id, taille_groupe, status_payment FROM reservations WHERE client_id = %s"
        if limit is not None:
            query += " LIMIT %s" % limit
        cursor.execute(query, (client_id,))
        results = cursor.fetchall()
        reservations = []
        for row in results:
            reservations.append(Reservation(*row))
        return reservations
    
    def add_reservation(self, reservation: Reservation) -> None:
        cursor = self.db_connection.cursor()
        query = """
        INSERT INTO reservations (client_id, espace_id, start_timestamp, end_timestamp, payment_type_id, taille_groupe, status_payment)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (reservation.client_id, reservation.espace_id, reservation.start_timestamp, reservation.end_timestamp, reservation.payment_type_id, reservation.taille_groupe, reservation.status_payment))
        self.db_connection.commit()

    def update_reservation_status(self, reservation_id: int, status_payment: bool) -> None:
        cursor = self.db_connection.cursor()
        query = "UPDATE reservations SET status_payment = %s WHERE reservation_id = %s"
        cursor.execute(query, (status_payment, reservation_id))
        self.db_connection.commit()

    def update_reservation(self, reservation: Reservation) -> None:
        cursor = self.db_connection.cursor()
        query = """
        UPDATE reservations
        SET client_id = %s, espace_id = %s, start_timestamp = %s, end_timestamp = %s, payment_type_id = %s, taille_groupe = %s, status_payment = %s
        WHERE reservation_id = %s
        """
        cursor.execute(query, (reservation.client_id, reservation.espace_id, reservation.start_timestamp, reservation.end_timestamp, reservation.payment_type_id, reservation.taille_groupe, reservation.status_payment, reservation.reservation_id))
        self.db_connection.commit()
    
    def delete_reservation(self, reservation_id: int) -> None:
        cursor = self.db_connection.cursor()
        query = "DELETE FROM reservations WHERE reservation_id = %s"
        cursor.execute(query, (reservation_id,))
        self.db_connection.commit()

    def get_reservations_by_espace(self, espace_id: int, limit: int = None) -> list[Reservation]:
        cursor = self.db_connection.cursor()
        query = "SELECT reservation_id, client_id, espace_id, start_timestamp, end_timestamp, payment_type_id, taille_groupe, status_payment FROM reservations WHERE espace_id = %s"
        if limit is not None:
            query += " LIMIT %s" % limit
        cursor.execute(query, (espace_id,))
        results = cursor.fetchall()
        reservations = []
        for row in results:
            reservations.append(Reservation(*row))
        return reservations
    
    def get_reservations_in_period(self, start_timestamp: str, end_timestamp: str = None) -> list[Reservation]:
        cursor = self.db_connection.cursor()
        query = "SELECT reservation_id, client_id, espace_id, start_timestamp, end_timestamp, payment_type_id, taille_groupe, status_payment FROM reservations WHERE start_timestamp >= %s"
        params = [start_timestamp]
        if end_timestamp is not None:
            query += " AND end_timestamp <= %s"
            params.append(end_timestamp)
        cursor.execute(query, tuple(params))
        results = cursor.fetchall()
        reservations = []
        for row in results:
            reservations.append(Reservation(*row))
        return reservations
    
    def get_reservation_status(self, reservation_id: int) -> ReservationStatus:
        cursor = self.db_connection.cursor()
        query = """
        SELECT rs.id, rs.status 
        FROM v_reservation_status v
        JOIN reservation_status rs ON v.status_id = rs.id
        WHERE v.reservation_id = ?
        """
        cursor.execute(query, (reservation_id,))
        result = cursor.fetchone()
        if result:
            # result index 0 is id, index 1 is status name
            return ReservationStatus(result[0], result[1])
        return None

    def get_reservations_by_status(self, status_name: str, limit: int = None) -> list[Reservation]:
        cursor = self.db_connection.cursor()
        query = """
        SELECT r.id, r.client_id, r.espace_id, r.timestamp_start, r.timestamp_end, 
               r.payment_type_id, r.size_group, r.status_payment
        FROM reservation r
        JOIN v_reservation_status v ON r.id = v.reservation_id
        JOIN reservation_status rs ON v.status_id = rs.id
        WHERE rs.status = ?
        """
        params = [status_name]
        
        if limit is not None:
            query += " LIMIT ?"
            params.append(limit)
            
        cursor.execute(query, tuple(params))
        results = cursor.fetchall()
        reservations = []
        for row in results:
            reservations.append(Reservation(*row))
        return reservations

    
