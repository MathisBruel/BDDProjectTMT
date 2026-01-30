import tkinter as tk
from tkinter import ttk
from datetime import datetime

COLORS = {
    "bg": "#F5F7FA",
    "header_bg": "#FFFFFF",
    "card_bg": "#FFFFFF",
    "text_primary": "#2D3748",
    "text_secondary": "#718096",
    "accent": "#4C51BF",
    "accent_light": "#EBF4FF",
    "success": "#48BB78",
    "warning": "#ED8936",
    "danger": "#F56565",
    "border": "#E2E8F0",
    "revenue": "#10B981"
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

def style_combobox(combobox):
    style = ttk.Style()
    style.theme_use('clam')
    style.configure('TCombobox',
        fieldbackground='white',
        background='white',
        borderwidth=1,
        relief='solid',
        padding=5
    )
    style.map('TCombobox',
        fieldbackground=[('readonly', 'white')],
        selectbackground=[('readonly', COLORS["accent_light"])],
        selectforeground=[('readonly', COLORS["accent"])]
    )

class StatCard(tk.Frame):
    def __init__(self, parent, title, value, subtext="", icon_color=COLORS["accent"]):
        super().__init__(parent, bg=COLORS["card_bg"], pady=20)
        self.configure(highlightbackground=COLORS["border"], highlightthickness=1)

        bar = tk.Frame(self, bg=icon_color, width=5)
        bar.place(relx=0, rely=0, relheight=1)

        content_padding = (35, 20)

        lbl_title = tk.Label(self, text=title.upper(), font=("Segoe UI", 8, "bold"), fg=COLORS["text_secondary"], bg=COLORS["card_bg"], anchor="w")
        lbl_title.pack(fill="x", padx=content_padding)

        self.lbl_value = tk.Label(self, text=value, font=FONTS["stat_value"], fg=COLORS["text_primary"], bg=COLORS["card_bg"], anchor="w")
        self.lbl_value.pack(fill="x", pady=(5, 0), padx=content_padding)

        if subtext:
            lbl_sub = tk.Label(self, text=subtext, font=FONTS["small"], fg=COLORS["text_secondary"], bg=COLORS["card_bg"], anchor="w")
            lbl_sub.pack(fill="x", pady=(5, 0), padx=content_padding)

    def set_value(self, new_value):
        self.lbl_value.config(text=new_value)

class HomeView(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master, bg=COLORS["bg"])
        self.pack(fill=tk.BOTH, expand=True)
        self.create_layout()

    def create_layout(self):
        header = tk.Frame(self, bg=COLORS["header_bg"], height=80, padx=30)
        header.pack(fill="x", side="top")
        
        title_label = tk.Label(header, text="Tableau de Bord", font=FONTS["h1"], fg=COLORS["text_primary"], bg=COLORS["header_bg"])
        title_label.pack(side="left", pady=20)

        header_controls = tk.Frame(header, bg=COLORS["header_bg"])
        header_controls.pack(side="right", pady=20)

        now = datetime.now()
        
        date_label = tk.Label(header_controls, text="Date:", font=("Segoe UI", 9), fg=COLORS["text_secondary"], bg=COLORS["header_bg"])
        date_label.pack(side="left", padx=(0, 8))
        
        self.day_var = tk.StringVar(value=str(now.day))
        days = [str(d) for d in range(1, 32)]
        self.day_combo = ttk.Combobox(header_controls, values=days, textvariable=self.day_var, state="readonly", width=4)
        style_combobox(self.day_combo)
        self.day_combo.pack(side="left", padx=3)

        self.month_names_fr = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", 
                       "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"]
        current_month_name = self.month_names_fr[now.month - 1]
        self.header_month_var = tk.StringVar(value=current_month_name)
        self.header_month_combo = ttk.Combobox(header_controls, values=self.month_names_fr, textvariable=self.header_month_var, state="readonly", width=12)
        style_combobox(self.header_month_combo)
        self.header_month_combo.pack(side="left", padx=3)
        
        current_year = now.year
        years = [str(y) for y in range(current_year - 2, current_year + 3)]
        self.header_year_var = tk.StringVar(value=str(current_year))
        self.header_year_combo = ttk.Combobox(header_controls, values=years, textvariable=self.header_year_var, state="readonly", width=6)
        style_combobox(self.header_year_combo)
        self.header_year_combo.pack(side="left", padx=3)

        refresh_btn = tk.Button(header_controls, text="Actualiser", bg=COLORS["accent"], fg="white", 
                                font=("Segoe UI", 9, "bold"), relief="flat", padx=15, pady=5,
                                cursor="hand2", command=self.on_global_refresh_click)
        refresh_btn.pack(side="left", padx=(15, 0))

        today_btn = tk.Button(header_controls, text="Aujourd'hui", bg=COLORS["header_bg"], fg=COLORS["accent"], 
                                font=("Segoe UI", 9, "bold"), relief="solid", borderwidth=1, padx=15, pady=5,
                                cursor="hand2", command=self.reset_date_today)
        today_btn.pack(side="left", padx=(10, 0))

        sep = tk.Frame(self, bg=COLORS["border"], height=1)
        sep.pack(fill="x")

        canvas_container = tk.Frame(self, bg=COLORS["bg"])
        canvas_container.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(canvas_container, orient="vertical")
        scrollbar.pack(side="right", fill="y")

        self.scrollable_canvas = tk.Canvas(canvas_container, bg=COLORS["bg"], highlightthickness=0, yscrollcommand=scrollbar.set)
        self.scrollable_canvas.pack(side="left", fill="both", expand=True)

        scrollbar.config(command=self.scrollable_canvas.yview)

        self.scrollable_frame = tk.Frame(self.scrollable_canvas, bg=COLORS["bg"])
        self.scrollable_canvas_window = self.scrollable_canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")

        self.scrollable_canvas.bind('<Configure>', self._on_canvas_configure)
        self.scrollable_frame.bind('<Configure>', self._on_frame_configure)
        
        import sys
        if sys.platform == "win32":
            self.scrollable_canvas.bind_all('<MouseWheel>', self._on_mousewheel)
        else:
            self.scrollable_canvas.bind_all('<Button-4>', self._on_mousewheel)
            self.scrollable_canvas.bind_all('<Button-5>', self._on_mousewheel)

        content = tk.Frame(self.scrollable_frame, bg=COLORS["bg"])
        content.pack(fill="both", expand=True, padx=30, pady=30)

        stats_container = tk.Frame(content, bg=COLORS["bg"])
        stats_container.pack(fill="x", pady=(0, 30))
        
        for i in range(4):
            stats_container.grid_columnconfigure(i, weight=1, uniform="group1")
        
        stats_container.grid_rowconfigure(0, weight=1)
        stats_container.grid_rowconfigure(1, weight=1)

        self.cards = {}
        
        self.cards['fill_rate'] = StatCard(stats_container, "Taux de Remplissage", "-", "Actuel", icon_color=COLORS["accent"])
        self.cards['fill_rate'].grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        self.cards['daily_revenue'] = StatCard(stats_container, "Revenus (Ce jour)", "-", "Généré", icon_color=COLORS["success"])
        self.cards['daily_revenue'].grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        self.cards['nb_today'] = StatCard(stats_container, "Réservations (Ce jour)", "-", "Clients attendus", icon_color=COLORS["warning"])
        self.cards['nb_today'].grid(row=0, column=2, sticky="nsew", padx=10, pady=10)

        self.cards['nb_upcoming'] = StatCard(stats_container, "Réservations (À venir)", "-", "Futures dates", icon_color=COLORS["warning"])
        self.cards['nb_upcoming'].grid(row=0, column=3, sticky="nsew", padx=10, pady=10)

        self.cards['nb_occupied'] = StatCard(stats_container, "Salles Occupées", "-", "Actuellement", icon_color=COLORS["success"])
        self.cards['nb_occupied'].grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        self.cards['nb_free'] = StatCard(stats_container, "Salles Libres", "-", "Disponibles", icon_color=COLORS["success"])
        self.cards['nb_free'].grid(row=1, column=1, sticky="nsew", padx=10, pady=10)

        self.cards['avg_duration'] = StatCard(stats_container, "Durée Moyenne", "-", "Par réservation", icon_color=COLORS["danger"])
        self.cards['avg_duration'].grid(row=1, column=2, sticky="nsew", padx=10, pady=10)

        graphs_container = tk.Frame(content, bg=COLORS["bg"])
        graphs_container.pack(fill="both", expand=True)

        graph_section = tk.Frame(graphs_container, bg=COLORS["card_bg"], highlightbackground=COLORS["border"], highlightthickness=1)
        graph_section.pack(fill="both", expand=True, pady=(0, 20))

        graph_header = tk.Frame(graph_section, bg=COLORS["card_bg"], padx=20, pady=15)
        graph_header.pack(fill="x")
        
        tk.Label(graph_header, text="Occupation des salles", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["card_bg"]).pack(side="left")
        
        filter_frame = tk.Frame(graph_header, bg=COLORS["card_bg"])
        filter_frame.pack(side="right")
        
        filter_label = tk.Label(filter_frame, text="Période:", font=("Segoe UI", 9), fg=COLORS["text_secondary"], bg=COLORS["card_bg"])
        filter_label.pack(side="left", padx=(0, 5))
        
        self.months = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", 
                       "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"]
        self.current_month = datetime.now().month - 1
        
        self.month_combo = ttk.Combobox(filter_frame, values=self.months, state="readonly", width=12)
        style_combobox(self.month_combo)
        self.month_combo.current(self.current_month)
        self.month_combo.pack(side="left", padx=3)
        self.month_combo.bind("<<ComboboxSelected>>", self.on_filter_change)

        current_year = datetime.now().year
        self.years = [str(y) for y in range(current_year - 2, current_year + 3)]
        
        self.year_combo = ttk.Combobox(filter_frame, values=self.years, state="readonly", width=6)
        style_combobox(self.year_combo)
        self.year_combo.set(str(current_year))
        self.year_combo.pack(side="left", padx=3)
        self.year_combo.bind("<<ComboboxSelected>>", self.on_filter_change)

        self.canvas = tk.Canvas(graph_section, bg="#FFFFFF", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        self.canvas.bind("<Configure>", self.draw_occupancy_graph)
        self.canvas.bind("<Motion>", self.on_graph_hover)

        revenue_section = tk.Frame(graphs_container, bg=COLORS["card_bg"], highlightbackground=COLORS["border"], highlightthickness=1)
        revenue_section.pack(fill="both", expand=True)

        revenue_header = tk.Frame(revenue_section, bg=COLORS["card_bg"], padx=20, pady=15)
        revenue_header.pack(fill="x")
        
        tk.Label(revenue_header, text="Revenus par jour", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["card_bg"]).pack(side="left")
        
        revenue_filter_frame = tk.Frame(revenue_header, bg=COLORS["card_bg"])
        revenue_filter_frame.pack(side="right")
        
        revenue_filter_label = tk.Label(revenue_filter_frame, text="Période:", font=("Segoe UI", 9), fg=COLORS["text_secondary"], bg=COLORS["card_bg"])
        revenue_filter_label.pack(side="left", padx=(0, 5))
        
        self.revenue_month_combo = ttk.Combobox(revenue_filter_frame, values=self.months, state="readonly", width=12)
        style_combobox(self.revenue_month_combo)
        self.revenue_month_combo.current(self.current_month)
        self.revenue_month_combo.pack(side="left", padx=3)
        self.revenue_month_combo.bind("<<ComboboxSelected>>", self.on_revenue_filter_change)

        self.revenue_year_combo = ttk.Combobox(revenue_filter_frame, values=self.years, state="readonly", width=6)
        style_combobox(self.revenue_year_combo)
        self.revenue_year_combo.set(str(current_year))
        self.revenue_year_combo.pack(side="left", padx=3)
        self.revenue_year_combo.bind("<<ComboboxSelected>>", self.on_revenue_filter_change)

        self.revenue_canvas = tk.Canvas(revenue_section, bg="#FFFFFF", highlightthickness=0)
        self.revenue_canvas.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        self.revenue_canvas.bind("<Configure>", self.draw_revenue_graph)
        self.revenue_canvas.bind("<Motion>", self.on_revenue_graph_hover)

    def _on_canvas_configure(self, event):
        canvas_width = event.width
        self.scrollable_canvas.itemconfig(self.scrollable_canvas_window, width=canvas_width)

    def _on_frame_configure(self, event):
        self.scrollable_canvas.configure(scrollregion=self.scrollable_canvas.bbox("all"))

    def _on_mousewheel(self, event):
        import sys
        if sys.platform == "win32":
            self.scrollable_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        else:
            if event.num == 4:
                self.scrollable_canvas.yview_scroll(-1, "units")
            elif event.num == 5:
                self.scrollable_canvas.yview_scroll(1, "units")

    def set_refresh_command(self, command):
        self.refresh_command = command

    def set_filter_command(self, command):
        self.filter_command = command

    def get_selected_date(self):
        try:
            d = int(self.day_var.get())
            m_name = self.header_month_var.get()
            m = self.month_names_fr.index(m_name) + 1
            y = int(self.header_year_var.get())
            return datetime(y, m, d).strftime("%Y-%m-%d")
        except:
             return None

    def reset_date_today(self):
        now = datetime.now()
        self.day_var.set(str(now.day))
        self.header_month_var.set(self.month_names_fr[now.month - 1])
        self.header_year_var.set(str(now.year))
        self.on_global_refresh_click()

    def on_global_refresh_click(self):
        if hasattr(self, 'refresh_command') and self.refresh_command:
            date_str = self.get_selected_date()
            self.refresh_command(date_str)
            
    def on_filter_change(self, event):
        if hasattr(self, 'filter_command') and self.filter_command:
            month_index = self.month_combo.current() + 1
            year = int(self.year_combo.get())
            self.revenue_month_combo.current(month_index - 1)
            self.revenue_year_combo.set(str(year))
            self.filter_command(month_index, year)

    def on_revenue_filter_change(self, event):
        if hasattr(self, 'filter_command') and self.filter_command:
            month_index = self.revenue_month_combo.current() + 1
            year = int(self.revenue_year_combo.get())
            self.month_combo.current(month_index - 1)
            self.year_combo.set(str(year))
            self.filter_command(month_index, year)

    def on_graph_hover(self, event):
        x, y = event.x, event.y
        self.canvas.delete("tooltip")
        
        if not hasattr(self, 'graph_points'): return

        limit_dist = 20
        closest_point = None
        
        for p in self.graph_points:
            dist = ((p['x'] - x)**2 + (p['y'] - y)**2)**0.5
            if dist < limit_dist:
                closest_point = p
                break
        
        if closest_point:
            self.draw_tooltip(closest_point, self.canvas)

    def on_revenue_graph_hover(self, event):
        x, y = event.x, event.y
        self.revenue_canvas.delete("tooltip")
        
        if not hasattr(self, 'revenue_graph_points'): return

        limit_dist = 20
        closest_point = None
        
        for p in self.revenue_graph_points:
            dist = ((p['x'] - x)**2 + (p['y'] - y)**2)**0.5
            if dist < limit_dist:
                closest_point = p
                break
        
        if closest_point:
            self.draw_revenue_tooltip(closest_point)

    def draw_tooltip(self, p, canvas):
        x, y = p['x'], p['y']
        text = f"Jour: {p['day']}\nRésa: {p['count']}"
        
        bg_id = canvas.create_rectangle(x + 10, y - 40, x + 100, y - 5, fill="#2D3748", outline="")
        text_id = canvas.create_text(x + 55, y - 22, text=text, fill="white", font=FONTS['small'], justify="center")
        
        canvas.addtag_withtag("tooltip", bg_id)
        canvas.addtag_withtag("tooltip", text_id)

    def draw_revenue_tooltip(self, p):
        x, y = p['x'], p['y']
        text = f"Jour: {p['day']}\nRevenu: {p['revenue']:.2f} €"
        
        bg_id = self.revenue_canvas.create_rectangle(x + 10, y - 40, x + 120, y - 5, fill="#2D3748", outline="")
        text_id = self.revenue_canvas.create_text(x + 65, y - 22, text=text, fill="white", font=FONTS['small'], justify="center")
        
        self.revenue_canvas.addtag_withtag("tooltip", bg_id)
        self.revenue_canvas.addtag_withtag("tooltip", text_id)

    def update_stats(self, stats):
        self.cards['fill_rate'].set_value(stats.get('fill_rate', '0%'))
        self.cards['daily_revenue'].set_value(stats.get('daily_revenue', '0 €'))
        self.cards['nb_today'].set_value(stats.get('nb_today', '0'))
        self.cards['nb_upcoming'].set_value(stats.get('nb_upcoming', '0'))
        self.cards['nb_occupied'].set_value(stats.get('nb_occupied', '0'))
        self.cards['nb_free'].set_value(stats.get('nb_free', '0'))
        self.cards['avg_duration'].set_value(stats.get('avg_duration', '-'))
        
        self.graph_data = stats.get('graph_data', [])
        self.graph_max_rooms = stats.get('max_rooms', 15)
        if self.graph_max_rooms == 0: self.graph_max_rooms = 15
        
        self.revenue_data = stats.get('revenue_data', [])
        
        self.draw_occupancy_graph()
        self.draw_revenue_graph()

    def draw_occupancy_graph(self, event=None):
        self.canvas.delete("all")
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        
        if w < 100 or h < 100: return

        margin_left = 50
        margin_bottom = 40
        margin_top = 20
        margin_right = 20
        
        graph_w = w - margin_left - margin_right
        graph_h = h - margin_bottom - margin_top

        data_points = getattr(self, 'graph_data', [])

        if data_points:
            max_in_period = max([count for _, count in data_points])
        else:
            max_in_period = 0
            
        y_max_scale = max(max_in_period + 2, 10)
        
        steps = 5
        for i in range(steps + 1):
            y_val = margin_top + (graph_h * (1 - i/steps))
            color = "#F0F0F0" if i > 0 else "#E2E8F0"
            self.canvas.create_line(margin_left, y_val, w - margin_right, y_val, fill=color, width=1)
            
            val_label = int(y_max_scale * (i/steps))
            self.canvas.create_text(margin_left - 10, y_val, text=str(val_label), fill=COLORS["text_secondary"], font=FONTS["small"], anchor="e")

        if not data_points:
            self.canvas.create_text(w/2, h/2, text="Pas de données pour cette période", fill=COLORS["text_secondary"], font=FONTS["body"])
            return

        coords = []
        days_in_month = 31
        
        self.graph_points = []

        data_points.sort(key=lambda x: x[0])

        for day, count in data_points:
            if day > days_in_month: days_in_month = day
            
            x = margin_left + ((day - 1) / (days_in_month - 1 or 1)) * graph_w
            
            safe_count = min(count, y_max_scale)
            y = margin_top + (1 - (safe_count / y_max_scale)) * graph_h
            coords.append((x, y))
            
            self.graph_points.append({'x': x, 'y': y, 'day': day, 'count': count})

        if len(coords) < 1: return

        if len(coords) == 1:
            coords.append(coords[0]) 

        poly_coords = [(margin_left, h - margin_bottom)] + coords + [(coords[-1][0], h - margin_bottom)]
        self.canvas.create_polygon(poly_coords, fill=COLORS["accent_light"], outline="")

        flat_coords = [c for coord in coords for c in coord]
        use_smooth = len(coords) > 2
        self.canvas.create_line(flat_coords, fill=COLORS["accent"], width=3, capstyle=tk.ROUND, joinstyle=tk.ROUND, smooth=use_smooth)

        for x, y in coords:
            self.canvas.create_oval(x-4, y-4, x+4, y+4, fill="white", outline=COLORS["accent"], width=2)

        for day in range(1, days_in_month + 1, 5):
             x = margin_left + ((day - 1) / (days_in_month - 1 or 1)) * graph_w
             self.canvas.create_text(x, h - margin_bottom + 15, text=f"J-{day}", fill=COLORS["text_secondary"], font=FONTS["small"])

    def draw_revenue_graph(self, event=None):
        self.revenue_canvas.delete("all")
        w = self.revenue_canvas.winfo_width()
        h = self.revenue_canvas.winfo_height()
        
        if w < 100 or h < 100: return

        margin_left = 50
        margin_bottom = 40
        margin_top = 20
        margin_right = 20
        
        graph_w = w - margin_left - margin_right
        graph_h = h - margin_bottom - margin_top

        data_points = getattr(self, 'revenue_data', [])

        if data_points:
            max_revenue = max([revenue for _, revenue in data_points])
        else:
            max_revenue = 0
            
        y_max_scale = max(max_revenue * 1.1, 100)
        
        steps = 5
        for i in range(steps + 1):
            y_val = margin_top + (graph_h * (1 - i/steps))
            color = "#F0F0F0" if i > 0 else "#E2E8F0"
            self.revenue_canvas.create_line(margin_left, y_val, w - margin_right, y_val, fill=color, width=1)
            
            val_label = f"{int(y_max_scale * (i/steps))} €"
            self.revenue_canvas.create_text(margin_left - 10, y_val, text=val_label, fill=COLORS["text_secondary"], font=FONTS["small"], anchor="e")

        if not data_points:
            self.revenue_canvas.create_text(w/2, h/2, text="Pas de données pour cette période", fill=COLORS["text_secondary"], font=FONTS["body"])
            return

        coords = []
        days_in_month = 31
        
        self.revenue_graph_points = []

        data_points.sort(key=lambda x: x[0])

        for day, revenue in data_points:
            if day > days_in_month: days_in_month = day
            
            x = margin_left + ((day - 1) / (days_in_month - 1 or 1)) * graph_w
            
            safe_revenue = min(revenue, y_max_scale)
            y = margin_top + (1 - (safe_revenue / y_max_scale)) * graph_h
            coords.append((x, y))
            
            self.revenue_graph_points.append({'x': x, 'y': y, 'day': day, 'revenue': revenue})

        if len(coords) < 1: return

        if len(coords) == 1:
            coords.append(coords[0]) 

        poly_coords = [(margin_left, h - margin_bottom)] + coords + [(coords[-1][0], h - margin_bottom)]
        self.revenue_canvas.create_polygon(poly_coords, fill="#D1FAE5", outline="")

        flat_coords = [c for coord in coords for c in coord]
        use_smooth = len(coords) > 2
        self.revenue_canvas.create_line(flat_coords, fill=COLORS["revenue"], width=3, capstyle=tk.ROUND, joinstyle=tk.ROUND, smooth=use_smooth)

        for x, y in coords:
            self.revenue_canvas.create_oval(x-4, y-4, x+4, y+4, fill="white", outline=COLORS["revenue"], width=2)

        for day in range(1, days_in_month + 1, 5):
             x = margin_left + ((day - 1) / (days_in_month - 1 or 1)) * graph_w
             self.revenue_canvas.create_text(x, h - margin_bottom + 15, text=f"J-{day}", fill=COLORS["text_secondary"], font=FONTS["small"])
