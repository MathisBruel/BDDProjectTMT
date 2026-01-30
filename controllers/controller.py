from dao.stats_dao import StatsDAO
from dao.espace_dao import EspaceDAO, EspaceSorted
from dao.client_dao import ClientDAO, ClientSorted
from dao.reservation_dao import ReservationDAO, ReservationSorted
import datetime

class Controller:
    def __init__(self, db_connection):
        self.db_connection = db_connection
        self.stats_dao = StatsDAO(db_connection)
        self.espace_dao = EspaceDAO(db_connection)
        self.client_dao = ClientDAO(db_connection)
        self.reservation_dao = ReservationDAO(db_connection)
        self.view = None
        
        # Initial State
        now = datetime.datetime.now()
        self.current_graph_month = now.month
        self.current_graph_year = now.year
        self.current_stat_date = now.strftime("%Y-%m-%d")
    
    def set_view(self, view):
        self.view = view

    def load_home_stats(self, date_str=None):
        """Récupère les statistiques. date_str provient du DatePicker global."""
        if date_str:
            self.current_stat_date = date_str
        
        self.refresh_view()

    def update_stats_for_date(self, month, year):
        """Met à jour le filtre du graphique (Mois/Année)"""
        self.current_graph_month = month
        self.current_graph_year = year
        self.refresh_view()

    def refresh_view(self):
        if not self.view or not hasattr(self.view, 'home_view'):
            return

        try:
            date_str = self.current_stat_date
            
            # 1. LIVE STATS (Sur la date sélectionnée)
            available_total, current_occupied = self.stats_dao.taux_remplissage(date_str)
            fill_rate = 0
            if available_total > 0:
                fill_rate = int((current_occupied / available_total) * 100)
            
            nb_today = self.stats_dao.reservation_counts(date_str)
            nb_upcoming = self.stats_dao.reservation_a_venir(date_str)
            nb_occupied = self.stats_dao.salles_occupees(date_str)
            nb_free = self.stats_dao.salles_non_occupees(date_str)
            daily_revenue = self.stats_dao.get_daily_revenue(date_str)

            avg_hours = self.stats_dao.duree_moyenne_reservation()
            h = int(avg_hours)
            m = int((avg_hours - h) * 60)
            avg_str = f"{h}h {m}m"

            # 2. GRAPH DATA (Mois/Année sélectionnés)
            graph_data = self.stats_dao.get_monthly_occupancy(self.current_graph_month, self.current_graph_year)
            revenue_data = self.stats_dao.get_monthly_revenue(self.current_graph_month, self.current_graph_year)

            # Construction du dictionnaire
            stats_data = {
                "fill_rate": f"{fill_rate}%",
                "daily_revenue": f"{daily_revenue:.2f} €",
                "nb_today": str(nb_today),
                "nb_upcoming": str(nb_upcoming),
                "nb_occupied": str(nb_occupied),
                "nb_free": str(nb_free),
                "avg_duration": avg_str,
                "graph_data": graph_data,
                "revenue_data": revenue_data,
                "max_rooms": available_total
            }

            self.view.home_view.update_stats(stats_data)

        except Exception as e:
            print(f"Erreur lors du chargement des stats: {e}")
            import traceback
            traceback.print_exc()

    def load_espaces(self, page=1, items_per_page=15, sort_by=None):
        """Charge les espaces avec pagination et tri"""
        try:
            offset = (page - 1) * items_per_page
            if sort_by is None:
                sort_by = EspaceSorted.ALPHABETICAL_ASC
            espaces = self.espace_dao.get_all_espaces_sorted(sort_by, limit=items_per_page, offset=offset)
            total_count = self.espace_dao.count_all_espaces()
            espace_types = self.espace_dao.get_all_espace_types()
            
            if self.view and hasattr(self.view, 'espace_view') and self.view.espace_view:
                self.view.espace_view.set_data(espaces, espace_types, total_count)
        except Exception as e:
            print(f"Erreur lors du chargement des espaces: {e}")
            import traceback
            traceback.print_exc()

    def create_espace(self, name, espace_type_id, capacity, location, description, available, price_per_hour):
        """Crée un nouvel espace"""
        try:
            self.espace_dao.add_espace(name, espace_type_id, capacity, location, description, available, price_per_hour)
            if self.view and hasattr(self.view, 'espace_view') and self.view.espace_view:
                self.view.espace_view.refresh_data()
        except Exception as e:
            print(f"Erreur lors de la création de l'espace: {e}")
            import traceback
            traceback.print_exc()
            raise

    def update_espace(self, espace_id, name, espace_type_id, capacity, location, description, available, price_per_hour):
        """Met à jour un espace"""
        try:
            self.espace_dao.update_espace(espace_id, name, espace_type_id, capacity, location, description, available, price_per_hour)
            if self.view and hasattr(self.view, 'espace_view') and self.view.espace_view:
                self.view.espace_view.refresh_data()
        except Exception as e:
            print(f"Erreur lors de la mise à jour de l'espace: {e}")
            import traceback
            traceback.print_exc()
            raise

    def delete_espace(self, espace_id):
        """Supprime un espace"""
        try:
            self.espace_dao.delete_espace(espace_id)
            if self.view and hasattr(self.view, 'espace_view') and self.view.espace_view:
                self.view.espace_view.refresh_data()
        except Exception as e:
            print(f"Erreur lors de la suppression de l'espace: {e}")
            import traceback
            traceback.print_exc()
            raise

    def load_clients(self, page=1, items_per_page=15, sort_by=None):
        """Charge les clients avec pagination et tri"""
        try:
            offset = (page - 1) * items_per_page
            if sort_by is None:
                sort_by = ClientSorted.ID_ASC
            clients = self.client_dao.get_all_clients_sorted(sort_by, limit=items_per_page, offset=offset)
            total_count = self.client_dao.count_all_clients()
            
            if self.view and hasattr(self.view, 'client_view') and self.view.client_view:
                self.view.client_view.set_data(clients, total_count)
        except Exception as e:
            print(f"Erreur lors du chargement des clients: {e}")
            import traceback
            traceback.print_exc()

    def create_client(self, name, surname, email, phone, address):
        """Crée un nouveau client"""
        try:
            self.client_dao.add_client(name, surname, email, phone, address)
            if self.view and hasattr(self.view, 'client_view') and self.view.client_view:
                self.view.client_view.refresh_data()
        except Exception as e:
            print(f"Erreur lors de la création du client: {e}")
            import traceback
            traceback.print_exc()
            raise

    def update_client(self, client_id, name, surname, email, phone, address):
        """Met à jour un client"""
        try:
            self.client_dao.update_client(client_id, name, surname, email, phone, address)
            if self.view and hasattr(self.view, 'client_view') and self.view.client_view:
                self.view.client_view.refresh_data()
        except Exception as e:
            print(f"Erreur lors de la mise à jour du client: {e}")
            import traceback
            traceback.print_exc()
            raise

    def delete_client(self, client_id):
        """Supprime un client"""
        try:
            self.client_dao.delete_client(client_id)
            if self.view and hasattr(self.view, 'client_view') and self.view.client_view:
                self.view.client_view.refresh_data()
        except Exception as e:
            print(f"Erreur lors de la suppression du client: {e}")
            import traceback
            traceback.print_exc()
            raise

    def load_reservations(self, page=1, items_per_page=15, sort_by=None):
        """Charge les réservations avec pagination et tri"""
        try:
            offset = (page - 1) * items_per_page
            if sort_by is None:
                sort_by = ReservationSorted.ID_ASC
            reservations = self.reservation_dao.get_all_reservations_sorted(sort_by, limit=items_per_page, offset=offset)
            total_count = self.reservation_dao.count_all_reservations()
            clients = self.client_dao.get_all_clients()
            espaces = self.espace_dao.get_all_espaces()
            payment_types = self.reservation_dao.get_all_payment_types()
            espace_types = self.espace_dao.get_all_espace_types()
            
            if self.view and hasattr(self.view, 'reservation_view') and self.view.reservation_view:
                self.view.reservation_view.set_data(reservations, clients, espaces, payment_types, total_count)
                self.view.reservation_view.set_espace_types(espace_types)
        except Exception as e:
            print(f"Erreur lors du chargement des réservations: {e}")
            import traceback
            traceback.print_exc()

    def check_reservation_availability(self, espace_id, timestamp_start, timestamp_end, exclude_reservation_id=None):
        """Vérifie si un espace est disponible pour une période"""
        try:
            return self.reservation_dao.check_espace_availability(espace_id, timestamp_start, timestamp_end, exclude_reservation_id)
        except Exception as e:
            print(f"Erreur lors de la vérification de disponibilité: {e}")
            return False

    def create_reservation(self, client_id, espace_id, timestamp_start, timestamp_end, payment_type_id, size_group, status_payment):
        """Crée une nouvelle réservation"""
        try:
            self.reservation_dao.add_reservation(client_id, espace_id, timestamp_start, timestamp_end, payment_type_id, size_group, status_payment)
            if self.view and hasattr(self.view, 'reservation_view') and self.view.reservation_view:
                self.view.reservation_view.refresh_data()
        except Exception as e:
            print(f"Erreur lors de la création de la réservation: {e}")
            import traceback
            traceback.print_exc()
            raise

    def update_reservation(self, reservation_id, client_id, espace_id, timestamp_start, timestamp_end, payment_type_id, size_group, status_payment):
        """Met à jour une réservation"""
        try:
            self.reservation_dao.update_reservation(reservation_id, client_id, espace_id, timestamp_start, timestamp_end, payment_type_id, size_group, status_payment)
            if self.view and hasattr(self.view, 'reservation_view') and self.view.reservation_view:
                self.view.reservation_view.refresh_data()
        except Exception as e:
            print(f"Erreur lors de la mise à jour de la réservation: {e}")
            import traceback
            traceback.print_exc()
            raise

    def delete_reservation(self, reservation_id):
        """Supprime une réservation"""
        try:
            self.reservation_dao.delete_reservation(reservation_id)
            if self.view and hasattr(self.view, 'reservation_view') and self.view.reservation_view:
                self.view.reservation_view.refresh_data()
        except Exception as e:
            print(f"Erreur lors de la suppression de la réservation: {e}")
            import traceback
            traceback.print_exc()
            raise
