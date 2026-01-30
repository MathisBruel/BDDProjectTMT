import tkinter as tk
from views.home_view import HomeView

class View(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Application MVC")
        self.geometry("1024x768")
        self.controller = None

        # Container principal
        self.container = tk.Frame(self, bg="#F5F7FA")
        self.container.pack(fill=tk.BOTH, expand=True)

        # --- Sidebar (Menu) ---
        self.sidebar = tk.Frame(self.container, bg="#2D3748", width=200)
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y)
        self.sidebar.pack_propagate(False) # Fixe la largeur

        # Titre Sidebar
        tk.Label(self.sidebar, text="HOTEL MANAGER", bg="#2D3748", fg="white", font=("Segoe UI", 14, "bold"), pady=20).pack(fill=tk.X)

        # Boutons du menu
        self.create_menu_button("Accueil", self.show_home)
        self.create_menu_button("Gestion Salles", lambda: print("Gestion Salles clicked"))
        self.create_menu_button("Réservations", lambda: print("Réservations clicked"))
        self.create_menu_button("Clientèle", lambda: print("Clientèle clicked"))
        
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

    def set_controller(self, controller):
        self.controller = controller
