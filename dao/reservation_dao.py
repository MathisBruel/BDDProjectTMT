from enum import Enum
from models.reservation import Reservation

class ReservationSorted(Enum):
    ID_ASC = "id ASC"
    ID_DESC = "id DESC"
    CLIENT_ASC = "client_id ASC"
    CLIENT_DESC = "client_id DESC"
    ESPACE_ASC = "espace_id ASC"
    ESPACE_DESC = "espace_id DESC"
    START_TIMESTAMP_ASC = "timestamp_start ASC"
    START_TIMESTAMP_DESC = "timestamp_start DESC"
    END_TIMESTAMP_ASC = "timestamp_end ASC"
    END_TIMESTAMP_DESC = "timestamp_end DESC"
    PAYMENT_TYPE_ASC = "payment_type_id ASC"
    PAYMENT_TYPE_DESC = "payment_type_id DESC"
    PAYMENT_STATUS_ASC = "status_payment ASC"
    PAYMENT_STATUS_DESC = "status_payment DESC"
    SIZE_GROUP_ASC = "size_group ASC"
    SIZE_GROUP_DESC = "size_group DESC"

class ReservationDAO:
    def __init__(self, db_connection):
        self.db_connection = db_connection
    
    def get_all_reservations(self, limit: int = None) -> list[Reservation]:
        cursor = self.db_connection.cursor()
        query = "SELECT id, client_id, espace_id, timestamp_start, timestamp_end, payment_type_id, size_group, status_payment FROM reservation"
        if limit is not None:
            query += f" LIMIT ?"
            cursor.execute(query, (limit,))
        else:
            cursor.execute(query)
        results = cursor.fetchall()
        reservations = []
        
        for row in results:
            reservations.append(Reservation(
                id=row['id'],
                client_id=row['client_id'],
                espace_id=row['espace_id'],
                timestamp_start=row['timestamp_start'],
                timestamp_end=row['timestamp_end'],
                payment_type_id=row['payment_type_id'],
                size_group=row['size_group'],
                status_payment=bool(row['status_payment'])
            ))
        return reservations
    
    def get_all_reservations_sorted(self, sort_by: ReservationSorted, limit: int = None, offset: int = 0) -> list[Reservation]:
        cursor = self.db_connection.cursor()
        query = f"""
            SELECT id, client_id, espace_id, timestamp_start, timestamp_end, payment_type_id, size_group, status_payment 
            FROM reservation 
            ORDER BY {sort_by.value}
        """
        if limit is not None:
            query += f" LIMIT ? OFFSET ?"
            cursor.execute(query, (limit, offset))
        else:
            cursor.execute(query)
        results = cursor.fetchall()
        reservations = []
        for row in results:
            reservations.append(Reservation(
                id=row['id'],
                client_id=row['client_id'],
                espace_id=row['espace_id'],
                timestamp_start=row['timestamp_start'],
                timestamp_end=row['timestamp_end'],
                payment_type_id=row['payment_type_id'],
                size_group=row['size_group'],
                status_payment=bool(row['status_payment'])
            ))
        return reservations
    
    def count_all_reservations(self) -> int:
        cursor = self.db_connection.cursor()
        query = "SELECT COUNT(*) as total FROM reservation"
        cursor.execute(query)
        result = cursor.fetchone()
        return result['total'] if result else 0
    
    def get_reservation_by_id(self, reservation_id: int) -> Reservation:
        cursor = self.db_connection.cursor()
        query = """
            SELECT id, client_id, espace_id, timestamp_start, timestamp_end, payment_type_id, size_group, status_payment
            FROM reservation
            WHERE id = ?
        """
        cursor.execute(query, (reservation_id,))
        result = cursor.fetchone()
        if result:
            return Reservation(
                id=result['id'],
                client_id=result['client_id'],
                espace_id=result['espace_id'],
                timestamp_start=result['timestamp_start'],
                timestamp_end=result['timestamp_end'],
                payment_type_id=result['payment_type_id'],
                size_group=result['size_group'],
                status_payment=bool(result['status_payment'])
            )
        return None
    
    def add_reservation(self, client_id: int, espace_id: int, timestamp_start: str, timestamp_end: str, payment_type_id: int, size_group: int, status_payment: bool) -> int:
        cursor = self.db_connection.cursor()
        query = """
            INSERT INTO reservation (client_id, espace_id, timestamp_start, timestamp_end, payment_type_id, size_group, status_payment)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        cursor.execute(query, (client_id, espace_id, timestamp_start, timestamp_end, payment_type_id, size_group, status_payment))
        self.db_connection.commit()
        return cursor.lastrowid

    def update_reservation(self, reservation_id: int, client_id: int, espace_id: int, timestamp_start: str, timestamp_end: str, payment_type_id: int, size_group: int, status_payment: bool) -> None:
        cursor = self.db_connection.cursor()
        query = """
            UPDATE reservation
            SET client_id = ?, espace_id = ?, timestamp_start = ?, timestamp_end = ?, payment_type_id = ?, size_group = ?, status_payment = ?
            WHERE id = ?
        """
        cursor.execute(query, (client_id, espace_id, timestamp_start, timestamp_end, payment_type_id, size_group, status_payment, reservation_id))
        self.db_connection.commit()
    
    def delete_reservation(self, reservation_id: int) -> None:
        cursor = self.db_connection.cursor()
        query = "DELETE FROM reservation WHERE id = ?"
        cursor.execute(query, (reservation_id,))
        self.db_connection.commit()

    def get_all_payment_types(self):
        cursor = self.db_connection.cursor()
        query = "SELECT id, type FROM payment_type ORDER BY id"
        cursor.execute(query)
        results = cursor.fetchall()
        types = []
        for row in results:
            types.append({'id': row['id'], 'name': row['type']})
        return types

    def check_espace_availability(self, espace_id: int, timestamp_start: str, timestamp_end: str, exclude_reservation_id: int = None) -> bool:
        """Vérifie si un espace est disponible pour une période donnée"""
        cursor = self.db_connection.cursor()
        query = """
            SELECT COUNT(*) as count
            FROM reservation
            WHERE espace_id = ? 
            AND (
                (timestamp_start <= ? AND timestamp_end > ?) OR
                (timestamp_start < ? AND timestamp_end >= ?) OR
                (timestamp_start >= ? AND timestamp_end <= ?)
            )
        """
        if exclude_reservation_id:
            query += " AND id != ?"
            cursor.execute(query, (espace_id, timestamp_start, timestamp_start, timestamp_end, timestamp_end, timestamp_start, timestamp_end, exclude_reservation_id))
        else:
            cursor.execute(query, (espace_id, timestamp_start, timestamp_start, timestamp_end, timestamp_end, timestamp_start, timestamp_end))
        result = cursor.fetchone()
        return result['count'] == 0 if result else True

    def get_available_espaces(self, timestamp_start: str, timestamp_end: str, min_capacity: int = None):
        """Retourne les espaces disponibles pour une période donnée"""
        cursor = self.db_connection.cursor()
        query = """
            SELECT DISTINCT e.id, e.name, e.espace_type_id, e.capacity, e.location, e.description, e.available, e.price_per_hour
            FROM espace e
            WHERE e.available = 1
            AND e.id NOT IN (
                SELECT espace_id
                FROM reservation
                WHERE (
                    (timestamp_start < ? AND timestamp_end > ?) OR
                    (timestamp_start < ? AND timestamp_end > ?) OR
                    (timestamp_start >= ? AND timestamp_end <= ?)
                )
            )
        """
        params = [timestamp_start, timestamp_start, timestamp_end, timestamp_end, timestamp_start, timestamp_end]
        
        if min_capacity:
            query += " AND e.capacity >= ?"
            params.append(min_capacity)
        
        query += " ORDER BY e.name"
        cursor.execute(query, tuple(params))
        results = cursor.fetchall()
        espaces = []
        for row in results:
            from models.espace import Espace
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
