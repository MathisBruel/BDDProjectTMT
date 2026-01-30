import tkinter as tk
from PIL import Image, ImageTk
from views.home_view import HomeView
from views.espace_view import EspaceView
from views.client_view import ClientView
from views.reservation_view import ReservationView

class View(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Toit, moi et les thunes")
        self.geometry("1024x768")
        self.minsize(1000, 650)
        self.controller = None

        # Load Logo
        self.logo_sidebar = None
        try:
            self.logo_path = "logoProjet.jpg"
            pil_img = Image.open(self.logo_path)
            # Window Icon
            self.logo_icon = ImageTk.PhotoImage(pil_img)
            self.iconphoto(True, self.logo_icon)
            
            # Sidebar Logo (Resize)
            # Resize to width 140, keeping aspect ratio
            base_width = 140
            w_percent = (base_width / float(pil_img.size[0]))
            h_size = int((float(pil_img.size[1]) * float(w_percent)))
            pil_img_resized = pil_img.resize((base_width, h_size), Image.Resampling.LANCZOS)
            self.logo_sidebar = ImageTk.PhotoImage(pil_img_resized)
        except Exception as e:
            print(f"Erreur chargement logo: {e}")

        # Container principal
        self.container = tk.Frame(self, bg="#F5F7FA")
        self.container.pack(fill=tk.BOTH, expand=True)

        # --- Sidebar (Menu) ---
        self.sidebar = tk.Frame(self.container, bg="#2D3748", width=230)
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y)
        self.sidebar.pack_propagate(False) # Fixe la largeur

        # Logo Widget
        if self.logo_sidebar:
             tk.Label(self.sidebar, image=self.logo_sidebar, bg="#2D3748").pack(pady=(30, 5))

        # Titre Sidebar
        tk.Label(self.sidebar, text="Toit, moi et les thunes", bg="#2D3748", fg="white", font=("Segoe UI", 12, "bold")).pack(fill=tk.X, pady=(5, 20))

        # Boutons du menu
        self.create_menu_button("Accueil", self.show_home)
        self.create_menu_button("Gestion Salles", self.show_espaces)
        self.create_menu_button("Réservations", self.show_reservations)
        self.create_menu_button("Clientèle", self.show_clients)
        
        # Scène vide (Frame contenu)
        self.main_frame = tk.Frame(self.container, bg="#F5F7FA")
        self.main_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.show_home()

    def create_menu_button(self, text, command):
        btn = tk.Button(self.sidebar, text=text, bg="#2D3748", fg="white", font=("Segoe UI", 10), 
                        bd=0, activebackground="#4A5568", activeforeground="white", 
                        cursor="hand2", command=command, anchor="w", padx=20, pady=10)
        btn.pack(fill=tk.X, pady=2)

    def show_home(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        self.home_view = HomeView(self.main_frame)
        self.home_view.pack(fill=tk.BOTH, expand=True)

        if self.controller:
            # Lier les commandes au contrôleur
            self.home_view.set_refresh_command(self.controller.load_home_stats)
            self.home_view.set_filter_command(self.controller.update_stats_for_date)
            self.controller.load_home_stats()

    def set_controller(self, controller):
        self.controller = controller
        # Appliquer les liaisons si la vue est déjà active
        if hasattr(self, 'home_view') and self.home_view:
             self.home_view.set_refresh_command(self.controller.load_home_stats)
             self.home_view.set_filter_command(self.controller.update_stats_for_date)
        if hasattr(self, 'espace_view') and self.espace_view:
             self.espace_view.set_load_command(self.controller.load_espaces)
             self.espace_view.set_create_command(self.controller.create_espace)
             self.espace_view.set_update_command(self.controller.update_espace)
             self.espace_view.set_delete_command(self.controller.delete_espace)
        if hasattr(self, 'client_view') and self.client_view:
             self.client_view.set_load_command(self.controller.load_clients)
             self.client_view.set_create_command(self.controller.create_client)
             self.client_view.set_update_command(self.controller.update_client)
             self.client_view.set_delete_command(self.controller.delete_client)
        if hasattr(self, 'reservation_view') and self.reservation_view:
             self.reservation_view.set_load_command(self.controller.load_reservations)
             self.reservation_view.set_create_command(self.controller.create_reservation)
             self.reservation_view.set_update_command(self.controller.update_reservation)
             self.reservation_view.set_delete_command(self.controller.delete_reservation)
    
    def show_espaces(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        self.espace_view = EspaceView(self.main_frame)
        self.espace_view.pack(fill=tk.BOTH, expand=True)

        if self.controller:
            self.espace_view.set_load_command(self.controller.load_espaces)
            self.espace_view.set_create_command(self.controller.create_espace)
            self.espace_view.set_update_command(self.controller.update_espace)
            self.espace_view.set_delete_command(self.controller.delete_espace)
            from dao.espace_dao import EspaceSorted
            self.controller.load_espaces(page=1, items_per_page=15, sort_by=EspaceSorted.ID_ASC)

    def show_clients(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        self.client_view = ClientView(self.main_frame)
        self.client_view.pack(fill=tk.BOTH, expand=True)

        if self.controller:
            self.client_view.set_load_command(self.controller.load_clients)
            self.client_view.set_create_command(self.controller.create_client)
            self.client_view.set_update_command(self.controller.update_client)
            self.client_view.set_delete_command(self.controller.delete_client)
            from dao.client_dao import ClientSorted
            self.controller.load_clients(page=1, items_per_page=15, sort_by=ClientSorted.ID_ASC)

    def show_reservations(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        self.reservation_view = ReservationView(self.main_frame)
        self.reservation_view.pack(fill=tk.BOTH, expand=True)

        if self.controller:
            self.reservation_view.set_load_command(self.controller.load_reservations)
            self.reservation_view.set_create_command(self.controller.create_reservation)
            self.reservation_view.set_update_command(self.controller.update_reservation)
            self.reservation_view.set_delete_command(self.controller.delete_reservation)
            self.reservation_view.set_check_availability_command(self.controller.check_reservation_availability)
            from dao.reservation_dao import ReservationSorted
            self.controller.load_reservations(page=1, items_per_page=15, sort_by=ReservationSorted.ID_ASC)

    def refresh_current_view(self):
        """Rafraîchit la vue active"""
        if hasattr(self, 'home_view'):
            if self.controller:
                self.controller.load_home_stats()
        elif hasattr(self, 'espace_view'):
            if self.controller:
                self.espace_view.refresh_data()
        elif hasattr(self, 'client_view'):
            if self.controller:
                self.client_view.refresh_data()
        elif hasattr(self, 'reservation_view'):
            if self.controller:
                self.reservation_view.refresh_data()
