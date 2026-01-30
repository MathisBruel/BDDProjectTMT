from models.reservation import Reservation

class StatsDAO:
    def __init__(self, db_connection):
        self.db_connection = db_connection

    def taux_remplissage(self) -> tuple[int, int]:
        cursor = self.db_connection.cursor()
        query1 = "SELECT COUNT(*) AS available_spaces FROM espace WHERE available = TRUE;"
        cursor.execute(query1)
        available = cursor.fetchone()[0]

        query2 = """
            SELECT COUNT(*) AS current_reservations FROM reservation
            WHERE timestamp_start <= NOW() AND timestamp_end >= NOW();
            """
        cursor.execute(query2)
        current_reservations = cursor.fetchone()[0]

        return (int(available), int(current_reservations))

    def reservation_aujourdhui(self) -> int:
        cursor = self.db_connection.cursor()
        query = """
            SELECT COUNT(*) AS today_reservations FROM reservation
            WHERE DATE(timestamp_start) = CURRENT_DATE;
            """
        cursor.execute(query)
        today_reservations = cursor.fetchone()[0]
        return int(today_reservations)
    
    def reservation_a_venir(self) -> int:
        cursor = self.db_connection.cursor()
        query = """
            SELECT COUNT(*) AS future_reservations FROM reservation
            WHERE DATE(timestamp_start) >= CURRENT_DATE;
            """
        cursor.execute(query)
        future_reservations = cursor.fetchone()[0]
        return int(future_reservations)
    
    def salles_occupees(self) -> int:
        cursor = self.db_connection.cursor()
        query = """
            SELECT COUNT(DISTINCT espace.id) AS occupied_rooms FROM reservation
            JOIN espace ON reservation.espace_id = espace.id
            WHERE reservation.timestamp_start <= NOW() AND reservation.timestamp_end >= NOW();
            """
        cursor.execute(query)
        occupied_rooms = cursor.fetchone()[0]
        return int(occupied_rooms)
    
    def salles_non_occupees(self) -> int:
        cursor = self.db_connection.cursor()
        query = """
            SELECT COUNT(*) AS unoccupied_rooms FROM espace
            WHERE espace.id NOT IN (
                SELECT DISTINCT espace.id FROM reservation
                JOIN espace ON reservation.espace_id = espace.id
                WHERE reservation.timestamp_start <= NOW() AND reservation.timestamp_end >= NOW()
            );
            """
        cursor.execute(query)
        unoccupied_rooms = cursor.fetchone()[0]
        return int(unoccupied_rooms)
    
    def duree_moyenne_reservation(self) -> float:
        cursor = self.db_connection.cursor()
        query = """
            SELECT AVG(EXTRACT(EPOCH FROM (timestamp_end - timestamp_start))/3600) AS avg_duration_hours
            FROM reservation;
            """
        cursor.execute(query)
        avg_duration = cursor.fetchone()[0]
        return float(avg_duration) if avg_duration is not None else 0.0