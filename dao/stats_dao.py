from models.reservation import Reservation

class StatsDAO:
    def __init__(self, db_connection):
        self.db_connection = db_connection

    def taux_remplissage(self, target_date=None) -> tuple[int, int]:
        target_date_str = target_date if target_date else "now"
        
        cursor = self.db_connection.cursor()
        query1 = "SELECT COUNT(*) AS available_spaces FROM espace WHERE available = 1;"
        cursor.execute(query1)
        res1 = cursor.fetchone()
        available = res1['available_spaces'] if res1 else 0

        # Occupied at a specific moment (e.g., noon) on that day?
        # Or "at least one reservation that day"?
        # Taux de remplissage usually implies Instantaneous.
        # "Taux de remplissage à la date actuelle" -> imply fill rate for that day. 
        # Let's say: percent of rooms that have AT LEAST one booking on that day.
        # OR percent of rooms occupied RIGHT NOW (if today) or at 12:00 if other day.
        # Let's use 12:00 as reference time for past/future dates.
        
        if target_date:
             # Check distinct rooms occupied between 00:00 and 23:59 of that day?
             # Just checking if the date overlaps with start/end
             query2 = """
                SELECT COUNT(DISTINCT espace_id) AS current_reservations 
                FROM reservation
                WHERE date(timestamp_start) <= ? AND date(timestamp_end) >= ?
             """
             cursor.execute(query2, (target_date, target_date))
        else:
             query2 = """
                SELECT COUNT(*) AS current_reservations FROM reservation
                WHERE timestamp_start <= datetime('now') AND timestamp_end >= datetime('now');
                """
             cursor.execute(query2)
             
        res2 = cursor.fetchone()
        current_reservations = res2['current_reservations'] if res2 else 0

        return (int(available), int(current_reservations))

    def reservation_counts(self, target_date__str) -> int:
        cursor = self.db_connection.cursor()
        query = """
            SELECT COUNT(*) AS today_reservations FROM reservation
            WHERE date(timestamp_start) = ?;
            """
        cursor.execute(query, (target_date__str,))
        res = cursor.fetchone()
        return int(res['today_reservations']) if res else 0
    
    def reservation_a_venir(self, target_date_str) -> int:
        cursor = self.db_connection.cursor()
        query = """
            SELECT COUNT(*) AS future_reservations FROM reservation
            WHERE date(timestamp_start) > ?;
            """
        cursor.execute(query, (target_date_str,))
        res = cursor.fetchone()
        return int(res['future_reservations']) if res else 0
    
    def salles_occupees(self, target_date=None) -> int:
        # Logic similar to taux_remplissage (distinct rooms booked on that day)
        # We'll use the same logic: rooms occupied at any point on that day?
        # Simpler: Rooms with a reservation overlapping that day.
        cursor = self.db_connection.cursor()
        
        if target_date:
             query = """
                SELECT COUNT(DISTINCT espace.id) AS occupied_rooms FROM reservation
                JOIN espace ON reservation.espace_id = espace.id
                WHERE date(timestamp_start) <= ? AND date(timestamp_end) >= ?
             """
             cursor.execute(query, (target_date, target_date))
        else:
             query = """
                SELECT COUNT(DISTINCT espace.id) AS occupied_rooms FROM reservation
                JOIN espace ON reservation.espace_id = espace.id
                WHERE reservation.timestamp_start <= datetime('now') AND reservation.timestamp_end >= datetime('now');
             """
             cursor.execute(query)
             
        res = cursor.fetchone()
        return int(res['occupied_rooms']) if res else 0
    
    def get_daily_revenue(self, target_date_str) -> float:
        cursor = self.db_connection.cursor()
        # Somme (Durée * Prix/Heure) pour les résas commençant ce jour
        query = """
            SELECT SUM(
                (julianday(r.timestamp_end) - julianday(r.timestamp_start)) * 24 * e.price_per_hour
            ) as total_revenue
            FROM reservation r
            JOIN espace e ON r.espace_id = e.id
            WHERE date(r.timestamp_start) = ?
        """
        cursor.execute(query, (target_date_str,))
        res = cursor.fetchone()
        return res['total_revenue'] if res and res['total_revenue'] else 0.0

    def salles_non_occupees(self, target_date=None) -> int:
        occupied = self.salles_occupees(target_date)
        # Total rooms
        cursor = self.db_connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM espace")
        total = cursor.fetchone()[0]
        return total - occupied
    
    def duree_moyenne_reservation(self) -> float:
        cursor = self.db_connection.cursor()
        # Calcul de la différence en jours (julianday), converti en heures (* 24)
        query = """
            SELECT AVG((julianday(timestamp_end) - julianday(timestamp_start)) * 24) AS avg_duration_hours
            FROM reservation;
            """
        cursor.execute(query)
        res = cursor.fetchone()
        avg = res['avg_duration_hours'] 
        return float(avg) if avg is not None else 0.0

    def get_monthly_occupancy(self, month=None, year=None) -> list[tuple[int, int]]:
        """
        Retourne une liste de tuples (jour, nombre_reservations) pour le mois donné.
        Si month/year sont None, utilise le mois courant.
        """
        cursor = self.db_connection.cursor()
        if month is None or year is None:
            # SQLite: strftime('%m', 'now') retourne '01'..'12'
            month_str = "strftime('%m', 'now')"
            year_str = "strftime('%Y', 'now')"
            date_filter = f"strftime('%Y-%m', timestamp_start) = strftime('%Y-%m', 'now')"
        else:
            date_filter = f"strftime('%m', timestamp_start) = '{month:02d}' AND strftime('%Y', timestamp_start) = '{year}'"

        # On veut compter pour chaque jour du mois combien de réservations sont actives
        # C'est complexe en SQL pur sans générer une série de dates.
        # Simplification pour l'instant : on compte les réservations qui COMMENCENT ce jour là
        # Ou mieux, on fait une boucle en Python, ou on utilise une requête approximative.
        # Pour une vraie occupation (salles occupées à midi par exemple) :
        
        # Approche simple : Nombre de réservations actives à un instant T (midi) de chaque jour
        # SQLite ne permet pas facilement de générer des séries (generate_series est une extension).
        # On va le faire en Python pour être sûr.
        
        # 1. Récupérer toutes les réservations du mois (qui chevauchent le mois)
        # On simplifie : Timestamp start dans le mois
        if month is None: # Cas 'now'
             query = """
                SELECT timestamp_start, timestamp_end 
                FROM reservation 
                WHERE strftime('%Y-%m', timestamp_start) = strftime('%Y-%m', 'now')
            """
        else:
            query = f"""
                SELECT timestamp_start, timestamp_end 
                FROM reservation 
                WHERE strftime('%m', timestamp_start) = '{month:02d}' 
                  AND strftime('%Y', timestamp_start) = '{year}'
            """
            
        cursor.execute(query)
        reservations = cursor.fetchall()
        
        # Traitement Python pour compter l'occupation par jour
        # On va créer un dict {day: count}
        import calendar
        from datetime import datetime
        
        # Si on n'a pas month/year explicite, on prend current
        now = datetime.now()
        cur_m = month if month else now.month
        cur_y = year if year else now.year
        
        num_days = calendar.monthrange(cur_y, cur_m)[1]
        daily_counts = {d: 0 for d in range(1, num_days + 1)}
        
        for row in reservations:
            start_str = row['timestamp_start']
            end_str = row['timestamp_end'] # Ajout de la date de fin
            try:
                start_dt = datetime.strptime(start_str, "%Y-%m-%d %H:%M:%S")
                end_dt = datetime.strptime(end_str, "%Y-%m-%d %H:%M:%S")
                
                # Pour chaque jour du mois, on vérifie si la réservation est active
                # Une réservation est active le jour J si :
                # (Start <= FinDuJourJ) AND (End >= DebutDuJourJ)
                # Ici on simplifie: si le jour J est compris dans [start_dt, end_dt] (inclusif)
                
                # Optimisation: on itère sur les jours couverts par la réservation
                # Mais attention aux débordements de mois. 
                # On va itérer sur tous les jours du mois ciblé et vérifier l'inclusion.
                
                month_start_date = datetime(cur_y, cur_m, 1)
                # month_end_date est calculé plus haut via num_days
                
                for d in range(1, num_days + 1):
                     # Créer une date pour ce jour (ex: à midi)
                     current_day_dt = datetime(cur_y, cur_m, d, 12, 0, 0)
                     
                     # Si la résa inclut ce moment
                     if start_dt <= current_day_dt <= end_dt:
                         daily_counts[d] += 1
                         
            except ValueError:
                continue

        return list(daily_counts.items())

    def get_monthly_revenue(self, month=None, year=None) -> list[tuple[int, float]]:
        """
        Retourne une liste de tuples (jour, revenu) pour le mois donné.
        Si month/year sont None, utilise le mois courant.
        """
        cursor = self.db_connection.cursor()
        
        import calendar
        from datetime import datetime
        
        now = datetime.now()
        cur_m = month if month else now.month
        cur_y = year if year else now.year
        
        num_days = calendar.monthrange(cur_y, cur_m)[1]
        daily_revenue = {d: 0.0 for d in range(1, num_days + 1)}
        
        if month is None:
            query = """
                SELECT timestamp_start, timestamp_end, e.price_per_hour
                FROM reservation r
                JOIN espace e ON r.espace_id = e.id
                WHERE strftime('%Y-%m', r.timestamp_start) = strftime('%Y-%m', 'now')
            """
        else:
            query = f"""
                SELECT timestamp_start, timestamp_end, e.price_per_hour
                FROM reservation r
                JOIN espace e ON r.espace_id = e.id
                WHERE strftime('%m', r.timestamp_start) = '{month:02d}' 
                  AND strftime('%Y', r.timestamp_start) = '{year}'
            """
        
        cursor.execute(query)
        reservations = cursor.fetchall()
        
        for row in reservations:
            start_str = row['timestamp_start']
            end_str = row['timestamp_end']
            price_per_hour = float(row['price_per_hour'])
            
            try:
                start_dt = datetime.strptime(start_str, "%Y-%m-%d %H:%M:%S")
                end_dt = datetime.strptime(end_str, "%Y-%m-%d %H:%M:%S")
                
                duration_hours = (end_dt - start_dt).total_seconds() / 3600
                revenue = duration_hours * price_per_hour
                
                start_day = start_dt.day
                if start_day <= num_days:
                    daily_revenue[start_day] += revenue
                    
            except ValueError:
                continue
        
        return list(daily_revenue.items())
