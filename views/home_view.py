import tkinter as tk
from tkinter import ttk

# --- Configuration du Design ---
COLORS = {
    "bg": "#F5F7FA",           # Arrière-plan global (Gris très clair)
    "header_bg": "#FFFFFF",    # Fond du header
    "card_bg": "#FFFFFF",      # Fond des cartes
    "text_primary": "#2D3748", # Texte principal (Gris foncé)
    "text_secondary": "#718096", # Texte secondaire (Gris moyen)
    "accent": "#4C51BF",       # Couleur accent (Indigo)
    "accent_light": "#EBF4FF", # Accent léger pour hover/bg
    "success": "#48BB78",      # Vert succès
    "warning": "#ED8936",      # Orange warning
    "danger": "#F56565",       # Rouge danger
    "border": "#E2E8F0"        # Bordures subtiles
}

FONTS = {
    "h1": ("Segoe UI", 24, "bold"),
    "h2": ("Segoe UI", 16, "bold"),
    "h3": ("Segoe UI", 12, "bold"),
    "body": ("Segoe UI", 10),
    "small": ("Segoe UI", 9),
    "stat_value": ("Segoe UI", 24, "bold"),
    "stat_label": ("Segoe UI", 10, "bold")
}

class StatCard(tk.Frame):
    """ Composant réutilisable pour afficher une statistique """
    def __init__(self, parent, title, value, subtext="", icon_color=COLORS["accent"]):
        # Correction: padx ne supporte pas le tuple dans le constructeur de Frame sur Windows/Tcl
        # On met le padding à 0 ici et on gère l'espacement via pack() sur les enfants
        super().__init__(parent, bg=COLORS["card_bg"], pady=20)
        
        # Style de bordure "Shadow" (simulé)
        self.configure(highlightbackground=COLORS["border"], highlightthickness=1)

        # Indicateur visuel (Barre de couleur à gauche)
        bar = tk.Frame(self, bg=icon_color, width=5)
        bar.place(relx=0, rely=0, relheight=1)

        # Padding interne pour le contenu textuel (Gauche=35 pour décaler de la barre, Droite=20)
        content_padding = (35, 20)

        # Titre
        lbl_title = tk.Label(self, text=title.upper(), font=("Segoe UI", 8, "bold"), fg=COLORS["text_secondary"], bg=COLORS["card_bg"], anchor="w")
        lbl_title.pack(fill="x", padx=content_padding)

        # Valeur Principale
        lbl_value = tk.Label(self, text=value, font=FONTS["stat_value"], fg=COLORS["text_primary"], bg=COLORS["card_bg"], anchor="w")
        lbl_value.pack(fill="x", pady=(5, 0), padx=content_padding)

        # Sous-texte
        if subtext:
            lbl_sub = tk.Label(self, text=subtext, font=FONTS["small"], fg=COLORS["text_secondary"], bg=COLORS["card_bg"], anchor="w")
            lbl_sub.pack(fill="x", pady=(5, 0), padx=content_padding)

class HomeView(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master, bg=COLORS["bg"])
        self.pack(fill=tk.BOTH, expand=True)
        self.create_layout()

    def create_layout(self):
        # 1. Header Bar
        header = tk.Frame(self, bg=COLORS["header_bg"], height=80, padx=30)
        header.pack(fill="x", side="top")
        
        # Titre dans le header
        title_label = tk.Label(header, text="Tableau de Bord", font=FONTS["h1"], fg=COLORS["text_primary"], bg=COLORS["header_bg"])
        title_label.pack(side="left", pady=20)

        # Date ou Info utilisateur (droite)
        date_label = tk.Label(header, text="Janvier 2026", font=FONTS["h3"], fg=COLORS["text_secondary"], bg=COLORS["header_bg"])
        date_label.pack(side="right", pady=20)

        # Separator
        sep = tk.Frame(self, bg=COLORS["border"], height=1)
        sep.pack(fill="x")

        # 2. Conteneur Principal (Scrollable si besoin, ici simple Frame avec padding)
        content = tk.Frame(self, bg=COLORS["bg"])
        content.pack(fill="both", expand=True, padx=30, pady=30)

        # --- GRID DES STATS ---
        stats_container = tk.Frame(content, bg=COLORS["bg"])
        stats_container.pack(fill="x", pady=(0, 30))
        # Configuration pour 3 colonnes flexibles (pour 6 cartes sur 2 lignes)
        # uniform="group1" assure que toutes les colonnes ont exactement la même largeur
        stats_container.grid_columnconfigure(0, weight=1, uniform="group1")
        stats_container.grid_columnconfigure(1, weight=1, uniform="group1")
        stats_container.grid_columnconfigure(2, weight=1, uniform="group1")
        # Les lignes s'étirent aussi de manière égale
        stats_container.grid_rowconfigure(0, weight=1)
        stats_container.grid_rowconfigure(1, weight=1)

        # TODO: Connecter avec les vraies données
        
        # LIGNE 1
        # Carte 1: Taux de remplissage
        card1 = StatCard(stats_container, "Taux de Remplissage", "65%", "Actuel", icon_color=COLORS["accent"])
        card1.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        # Carte 2: Réservations Aujourd'hui
        card2 = StatCard(stats_container, "Réservations (Ce jour)", "8", "Clients attendus", icon_color=COLORS["warning"])
        card2.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        # Carte 3: Réservations à venir
        card3 = StatCard(stats_container, "Réservations (À venir)", "42", "Futures dates", icon_color=COLORS["warning"])
        card3.grid(row=0, column=2, sticky="nsew", padx=10, pady=10)

        # LIGNE 2
        # Carte 4: Salles occupées
        card4 = StatCard(stats_container, "Salles Occupées", "3", "Sur 15 salles", icon_color=COLORS["success"])
        card4.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        # Carte 5: Salles libres
        card5 = StatCard(stats_container, "Salles Libres", "12", "Disponibles", icon_color=COLORS["success"])
        card5.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)

        # Carte 6: Durée Moyenne
        card6 = StatCard(stats_container, "Durée Moyenne", "1h 45m", "Par réservation", icon_color=COLORS["danger"])
        card6.grid(row=1, column=2, sticky="nsew", padx=10, pady=10)

        # --- SECTION GRAPHIQUE ---
        graph_section = tk.Frame(content, bg=COLORS["card_bg"], highlightbackground=COLORS["border"], highlightthickness=1)
        graph_section.pack(fill="both", expand=True)

        # Header du Graphique
        graph_header = tk.Frame(graph_section, bg=COLORS["card_bg"], padx=20, pady=15)
        graph_header.pack(fill="x")
        
        tk.Label(graph_header, text="Occupation des salles", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["card_bg"]).pack(side="left")

        # Filtre (Combobox stylisé)
        # TODO: Rendre fonctionnel
        filter_frame = tk.Frame(graph_header, bg=COLORS["card_bg"])
        filter_frame.pack(side="right")
        ttk.Label(filter_frame, text="Période :", background=COLORS["card_bg"]).pack(side="left", padx=5)
        period_combo = ttk.Combobox(filter_frame, values=["Ce mois", "Mois dernier"], state="readonly")
        period_combo.current(0)
        period_combo.pack(side="left")

        # Canvas
        self.canvas = tk.Canvas(graph_section, bg="#FFFFFF", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Bind resize event pour redessiner le graph
        self.canvas.bind("<Configure>", self.draw_occupancy_graph)

    def draw_occupancy_graph(self, event=None):
        """Dessine un graphique plus esthétique"""
        self.canvas.delete("all")
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        
        if w < 100 or h < 100: return # Trop petit pour dessiner

        # Settings
        margin_left = 50
        margin_bottom = 40
        margin_top = 20
        margin_right = 20
        
        graph_w = w - margin_left - margin_right
        graph_h = h - margin_bottom - margin_top

        # TODO: Données réelles
        max_rooms = 15
        data_points = [
            (1, 4), (3, 6), (5, 2), (7, 8), (9, 12), (11, 14), (13, 10),
            (15, 6), (17, 8), (19, 11), (21, 5), (23, 7), (25, 9), (27, 12), (30, 8)
        ]

        # Grille de fond (Lignes horizontales)
        steps = 5
        for i in range(steps + 1):
            y_val = margin_top + (graph_h * (1 - i/steps))
            color = "#F0F0F0" if i > 0 else "#E2E8F0" # Ligne du bas plus sombre
            self.canvas.create_line(margin_left, y_val, w - margin_right, y_val, fill=color, width=1)
            
            # Label Y
            room_count = int(max_rooms * (i/steps))
            self.canvas.create_text(margin_left - 10, y_val, text=str(room_count), fill=COLORS["text_secondary"], font=FONTS["small"], anchor="e")

        # Tracé de la courbe (Lissé visuellement avec polygone pour l'aire)
        # On va créer une liste de coordonées pour le polygone (fill) et la ligne
        coords = []
        days_in_month = 31
        
        for day, count in data_points:
            x = margin_left + (day / days_in_month) * graph_w
            y = margin_top + (1 - (count / max_rooms)) * graph_h
            coords.append((x, y))

        if len(coords) < 2: return

        # 1. Dessiner l'aire sous la courbe (Astuce: Polygon fermé)
        poly_coords = [(margin_left, h - margin_bottom)] + coords + [(coords[-1][0], h - margin_bottom)]
        # Note: Tkinter ne supporte pas la transparence alpha nativement facilement sans images, 
        # on utilise une couleur claire solide pour "simuler"
        self.canvas.create_polygon(poly_coords, fill=COLORS["accent_light"], outline="")

        # 2. Dessiner la ligne
        # On peut lisser la ligne (option smooth=True)
        flat_coords = [c for coord in coords for c in coord]
        self.canvas.create_line(flat_coords, fill=COLORS["accent"], width=3, capstyle=tk.ROUND, joinstyle=tk.ROUND, smooth=True)

        # 3. Dessiner les points (dots)
        for x, y in coords:
            # Cercle blanc avec bordure couleur accent
            self.canvas.create_oval(x-4, y-4, x+4, y+4, fill="white", outline=COLORS["accent"], width=2)
            
            # (Optionnel) Tooltip simulé sur le dernier point ou le plus haut ?
            # Pour l'instant on garde simple

        # Labels Axe X (Jours)
        # On affiche 1 jour sur 5 pour ne pas surcharger
        for day in range(1, 32, 5):
            x = margin_left + (day / days_in_month) * graph_w
            self.canvas.create_text(x, h - margin_bottom + 15, text=f"J-{day}", fill=COLORS["text_secondary"], font=FONTS["small"])

