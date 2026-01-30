import tkinter as tk
from tkinter import ttk, messagebox
from views.home_view import COLORS, FONTS
from datetime import datetime, timedelta
import calendar

class SearchableCombobox(tk.Frame):
    def __init__(self, parent, label_text, items, display_func=None, search_func=None, on_select=None):
        super().__init__(parent, bg=COLORS["bg"])
        self.items = items
        self.display_func = display_func or (lambda x: str(x))
        self.search_func = search_func
        self.on_select = on_select
        self.selected_item = None
        
        tk.Label(self, text=label_text, font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        
        search_frame = tk.Frame(self, bg=COLORS["bg"])
        search_frame.pack(fill="x", pady=(0, 5))
        
        self.search_var = tk.StringVar()
        self.search_entry = tk.Entry(search_frame, textvariable=self.search_var, font=FONTS["body"], width=40)
        self.search_entry.pack(fill="x", side="left")
        self.search_entry.bind("<KeyRelease>", self.on_search)
        
        search_icon = tk.Label(search_frame, text="🔍", font=("Segoe UI", 12), bg=COLORS["bg"])
        search_icon.pack(side="left", padx=(5, 0))
        
        self.listbox_frame = tk.Frame(self, bg=COLORS["card_bg"], highlightbackground=COLORS["border"], highlightthickness=1)
        self.listbox_frame.pack(fill="both", expand=True, pady=(0, 15))
        
        scrollbar = tk.Scrollbar(self.listbox_frame)
        scrollbar.pack(side="right", fill="y")
        
        self.listbox = tk.Listbox(self.listbox_frame, font=FONTS["body"], yscrollcommand=scrollbar.set, height=6)
        self.listbox.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.listbox.yview)
        
        self.listbox.bind("<<ListboxSelect>>", self.on_listbox_select)
        self.update_listbox()
        
    def on_search(self, event=None):
        self.update_listbox()
        
    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        search_text = self.search_var.get().lower().strip()
        words = [w for w in search_text.split() if w]
        
        filtered_items = []
        for item in self.items:
            display_text = self.display_func(item).lower()
            if not words:
                match = True
            else:
                match = all(w in display_text for w in words)
            if match:
                if self.search_func:
                    if self.search_func(item, search_text):
                        filtered_items.append(item)
                else:
                    filtered_items.append(item)
        
        for item in filtered_items:
            self.listbox.insert(tk.END, self.display_func(item))
        
        self.filtered_items = filtered_items
        
    def on_listbox_select(self, event):
        selection = self.listbox.curselection()
        if selection:
            index = selection[0]
            if index < len(self.filtered_items):
                self.selected_item = self.filtered_items[index]
                if self.on_select:
                    self.on_select(self.selected_item)
                    
    def get_selected(self):
        return self.selected_item
    
    def set_selected(self, item):
        self.selected_item = item
        if item:
            display_text = self.display_func(item)
            for i, filtered_item in enumerate(self.filtered_items):
                if filtered_item == item:
                    self.listbox.selection_set(i)
                    self.listbox.see(i)
                    break

class DateTimePicker(tk.Frame):
    def __init__(self, parent, label_text, initial_datetime=None):
        super().__init__(parent, bg=COLORS["bg"])
        self.datetime_value = initial_datetime or datetime.now()
        
        tk.Label(self, text=label_text, font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        
        picker_frame = tk.Frame(self, bg=COLORS["bg"])
        picker_frame.pack(fill="x", pady=(0, 15))
        
        date_frame = tk.Frame(picker_frame, bg=COLORS["bg"])
        date_frame.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        self.day_var = tk.StringVar(value=str(self.datetime_value.day))
        self.month_var = tk.StringVar(value=str(self.datetime_value.month))
        self.year_var = tk.StringVar(value=str(self.datetime_value.year))
        self.hour_var = tk.StringVar(value=f"{self.datetime_value.hour:02d}")
        self.minute_var = tk.StringVar(value=f"{self.datetime_value.minute:02d}")
        
        tk.Label(date_frame, text="Jour", font=FONTS["small"], fg=COLORS["text_secondary"], bg=COLORS["bg"]).pack(anchor="w")
        self.day_combo = ttk.Combobox(date_frame, textvariable=self.day_var, state="readonly", width=5)
        self.update_days()
        self.day_combo.pack(fill="x", pady=(2, 0))
        self.day_combo.bind("<<ComboboxSelected>>", lambda e: self.update_datetime())
        
        tk.Label(date_frame, text="Mois", font=FONTS["small"], fg=COLORS["text_secondary"], bg=COLORS["bg"]).pack(anchor="w", pady=(10, 0))
        self.month_combo = ttk.Combobox(date_frame, textvariable=self.month_var, state="readonly", width=5)
        self.month_combo['values'] = [str(m) for m in range(1, 13)]
        self.month_combo.pack(fill="x", pady=(2, 0))
        self.month_combo.bind("<<ComboboxSelected>>", lambda e: self.on_month_year_change())
        
        tk.Label(date_frame, text="Année", font=FONTS["small"], fg=COLORS["text_secondary"], bg=COLORS["bg"]).pack(anchor="w", pady=(10, 0))
        self.year_combo = ttk.Combobox(date_frame, textvariable=self.year_var, state="readonly", width=5)
        current_year = datetime.now().year
        self.year_combo['values'] = [str(y) for y in range(current_year, current_year + 2)]
        self.year_combo.pack(fill="x", pady=(2, 0))
        self.year_combo.bind("<<ComboboxSelected>>", lambda e: self.on_month_year_change())
        
        time_frame = tk.Frame(picker_frame, bg=COLORS["bg"])
        time_frame.pack(side="left", fill="x", expand=True)
        
        tk.Label(time_frame, text="Heure", font=FONTS["small"], fg=COLORS["text_secondary"], bg=COLORS["bg"]).pack(anchor="w")
        hour_combo = ttk.Combobox(time_frame, textvariable=self.hour_var, state="readonly", width=5)
        hour_combo['values'] = [f"{h:02d}" for h in range(24)]
        hour_combo.pack(fill="x", pady=(2, 0))
        hour_combo.bind("<<ComboboxSelected>>", lambda e: self.update_datetime())
        
        tk.Label(time_frame, text="Minute", font=FONTS["small"], fg=COLORS["text_secondary"], bg=COLORS["bg"]).pack(anchor="w", pady=(10, 0))
        minute_combo = ttk.Combobox(time_frame, textvariable=self.minute_var, state="readonly", width=5)
        minute_combo['values'] = [f"{m:02d}" for m in range(0, 60, 15)]
        minute_combo.pack(fill="x", pady=(2, 0))
        minute_combo.bind("<<ComboboxSelected>>", lambda e: self.update_datetime())
        
    def update_days(self):
        try:
            month = int(self.month_var.get())
            year = int(self.year_var.get())
            num_days = calendar.monthrange(year, month)[1]
            self.day_combo['values'] = [str(d) for d in range(1, num_days + 1)]
            
            current_day = int(self.day_var.get())
            if current_day > num_days:
                self.day_var.set(str(num_days))
        except:
            self.day_combo['values'] = [str(d) for d in range(1, 32)]
            
    def on_month_year_change(self):
        self.update_days()
        self.update_datetime()
        
    def update_datetime(self):
        try:
            day = int(self.day_var.get())
            month = int(self.month_var.get())
            year = int(self.year_var.get())
            hour = int(self.hour_var.get())
            minute = int(self.minute_var.get())
            self.datetime_value = datetime(year, month, day, hour, minute)
        except Exception as e:
            pass
            
    def get_datetime(self):
        return self.datetime_value
    
    def get_datetime_string(self):
        return self.datetime_value.strftime("%Y-%m-%d %H:%M:%S")

class ReservationDialog:
    def __init__(self, parent, clients, espaces, espace_types, payment_types, reservation=None, check_availability_callback=None):
        self.parent = parent
        self.clients = clients
        self.espaces = espaces
        self.espace_types = espace_types
        self.payment_types = payment_types
        self.reservation = reservation
        self.check_availability_callback = check_availability_callback
        self.selected_client = None
        self.selected_espace = None
        self.selected_payment_type = None
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Nouvelle Réservation" if reservation is None else "Modifier la Réservation")
        self.dialog.geometry("700x800")
        self.dialog.minsize(650, 700)
        self.dialog.configure(bg=COLORS["bg"])
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_dialog()
        
    def create_dialog(self):
        canvas_container = tk.Frame(self.dialog, bg=COLORS["bg"])
        canvas_container.pack(fill="both", expand=True)
        
        scrollbar = tk.Scrollbar(canvas_container, orient="vertical")
        scrollbar.pack(side="right", fill="y")
        
        canvas = tk.Canvas(canvas_container, bg=COLORS["bg"], highlightthickness=0, yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=canvas.yview)
        
        content_frame = tk.Frame(canvas, bg=COLORS["bg"], padx=30, pady=20)
        canvas_window = canvas.create_window((0, 0), window=content_frame, anchor="nw")
        
        def configure_scroll_region(event):
            canvas.configure(scrollregion=canvas.bbox("all"))
            canvas_width = event.width
            canvas.itemconfig(canvas_window, width=canvas_width)
        
        content_frame.bind('<Configure>', configure_scroll_region)
        canvas.bind('<Configure>', lambda e: canvas.itemconfig(canvas_window, width=e.width))
        
        import sys
        def on_mousewheel(event):
            try:
                if canvas.winfo_exists():
                    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
            except (tk.TclError, AttributeError):
                pass
        
        if sys.platform == "win32":
            canvas.bind('<MouseWheel>', on_mousewheel)
            self.dialog.bind('<MouseWheel>', on_mousewheel)
        
        section1 = tk.Frame(content_frame, bg=COLORS["card_bg"], highlightbackground=COLORS["border"], highlightthickness=1, padx=20, pady=15)
        section1.pack(fill="x", pady=(0, 15))
        
        tk.Label(section1, text="1. Sélection du Client", font=FONTS["h2"], fg=COLORS["accent"], bg=COLORS["card_bg"]).pack(anchor="w", pady=(0, 10))
        
        def client_search_match(c, s):
            words = [w for w in s.lower().split() if w]
            if not words:
                return True
            return all(
                w in c.name.lower() or w in c.surname.lower() or w in (c.email or "").lower()
                for w in words
            )
        
        self.client_search = SearchableCombobox(
            section1,
            "Rechercher un client",
            self.clients,
            display_func=lambda c: f"{c.name} {c.surname} ({c.email})",
            search_func=client_search_match,
            on_select=self.on_client_select
        )
        self.client_search.pack(fill="x", pady=(0, 10))
        
        self.client_info_frame = tk.Frame(section1, bg=COLORS["accent_light"], padx=10, pady=10)
        self.client_info_frame.pack(fill="x")
        self.client_info_label = tk.Label(self.client_info_frame, text="Aucun client sélectionné", 
                                          font=FONTS["body"], fg=COLORS["text_primary"], bg=COLORS["accent_light"])
        self.client_info_label.pack(anchor="w")
        
        section2 = tk.Frame(content_frame, bg=COLORS["card_bg"], highlightbackground=COLORS["border"], highlightthickness=1, padx=20, pady=15)
        section2.pack(fill="x", pady=(0, 15))
        
        tk.Label(section2, text="2. Sélection de la Date et Heure", font=FONTS["h2"], fg=COLORS["accent"], bg=COLORS["card_bg"]).pack(anchor="w", pady=(0, 10))
        
        date_time_frame = tk.Frame(section2, bg=COLORS["card_bg"])
        date_time_frame.pack(fill="x", pady=(0, 10))
        
        start_dt = None
        end_dt = None
        if self.reservation:
            try:
                start_dt = datetime.strptime(self.reservation.timestamp_start[:16], "%Y-%m-%d %H:%M")
                end_dt = datetime.strptime(self.reservation.timestamp_end[:16], "%Y-%m-%d %H:%M")
            except:
                start_dt = datetime.now()
                end_dt = datetime.now() + timedelta(hours=2)
        else:
            start_dt = datetime.now().replace(minute=0, second=0) + timedelta(hours=1)
            end_dt = start_dt + timedelta(hours=2)
        
        self.start_picker = DateTimePicker(date_time_frame, "Date et heure de début", start_dt)
        self.start_picker.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        self.end_picker = DateTimePicker(date_time_frame, "Date et heure de fin", end_dt)
        self.end_picker.pack(side="left", fill="x", expand=True)
        
        duration_frame = tk.Frame(section2, bg=COLORS["accent_light"], padx=10, pady=10)
        duration_frame.pack(fill="x")
        self.duration_label = tk.Label(duration_frame, text="Durée: -", 
                                       font=FONTS["body"], fg=COLORS["text_primary"], bg=COLORS["accent_light"])
        self.duration_label.pack(anchor="w")
        
        def update_all():
            self.start_picker.update_datetime()
            self.end_picker.update_datetime()
            self.update_duration()
            self.check_availability()
            
        self.start_picker.day_var.trace('w', lambda *args: update_all())
        self.start_picker.month_var.trace('w', lambda *args: update_all())
        self.start_picker.year_var.trace('w', lambda *args: update_all())
        self.start_picker.hour_var.trace('w', lambda *args: update_all())
        self.start_picker.minute_var.trace('w', lambda *args: update_all())
        self.end_picker.day_var.trace('w', lambda *args: update_all())
        self.end_picker.month_var.trace('w', lambda *args: update_all())
        self.end_picker.year_var.trace('w', lambda *args: update_all())
        self.end_picker.hour_var.trace('w', lambda *args: update_all())
        self.end_picker.minute_var.trace('w', lambda *args: update_all())
        
        self.update_duration()
        
        section3 = tk.Frame(content_frame, bg=COLORS["card_bg"], highlightbackground=COLORS["border"], highlightthickness=1, padx=20, pady=15)
        section3.pack(fill="x", pady=(0, 15))
        
        tk.Label(section3, text="3. Recherche de Salle", font=FONTS["h2"], fg=COLORS["accent"], bg=COLORS["card_bg"]).pack(anchor="w", pady=(0, 10))
        
        filter_frame = tk.Frame(section3, bg=COLORS["card_bg"])
        filter_frame.pack(fill="x", pady=(0, 10))
        
        tk.Label(filter_frame, text="Filtres:", font=FONTS["body"], fg=COLORS["text_secondary"], bg=COLORS["card_bg"]).pack(side="left", padx=(0, 10))
        
        self.capacity_var = tk.StringVar(value="")
        capacity_entry = tk.Entry(filter_frame, textvariable=self.capacity_var, font=FONTS["body"], width=10)
        capacity_entry.pack(side="left", padx=5)
        capacity_entry.bind("<KeyRelease>", lambda e: self.filter_espaces())
        
        tk.Label(filter_frame, text="Capacité min", font=FONTS["small"], fg=COLORS["text_secondary"], bg=COLORS["card_bg"]).pack(side="left", padx=(0, 15))
        
        self.type_var = tk.StringVar(value="Tous")
        type_combo = ttk.Combobox(filter_frame, textvariable=self.type_var, state="readonly", width=15)
        type_values = ["Tous"] + [f"{t.type_id} - {t.name}" for t in self.espace_types]
        type_combo['values'] = type_values
        type_combo.pack(side="left", padx=5)
        type_combo.bind("<<ComboboxSelected>>", lambda e: self.filter_espaces())
        
        def espace_search_match(e, s):
            words = [w for w in s.lower().split() if w]
            if not words:
                return True
            name_lower = e.name.lower()
            location_lower = (e.location or "").lower()
            return all(
                w in name_lower or w in location_lower or w in str(e.capacity)
                for w in words
            )
        
        available_espaces = [e for e in self.espaces if e.available]
        if self.reservation:
            current_espace = next((e for e in self.espaces if e.id == self.reservation.espace_id), None)
            if current_espace and current_espace not in available_espaces:
                available_espaces = [current_espace] + available_espaces
        self.espace_search = SearchableCombobox(
            section3,
            "Rechercher une salle",
            available_espaces,
            display_func=lambda e: f"{e.name} - Capacité: {e.capacity} - {e.location or 'N/A'} - {e.price_per_hour:.2f}€/h",
            search_func=espace_search_match,
            on_select=self.on_espace_select
        )
        self.espace_search.pack(fill="x", pady=(0, 10))
        self.all_espaces = self.espaces
        
        self.espace_info_frame = tk.Frame(section3, bg=COLORS["accent_light"], padx=10, pady=10)
        self.espace_info_frame.pack(fill="x")
        self.espace_info_label = tk.Label(self.espace_info_frame, text="Aucune salle sélectionnée", 
                                          font=FONTS["body"], fg=COLORS["text_primary"], bg=COLORS["accent_light"])
        self.espace_info_label.pack(anchor="w")
        
        self.availability_label = tk.Label(self.espace_info_frame, text="", 
                                           font=FONTS["small"], fg=COLORS["danger"], bg=COLORS["accent_light"])
        self.availability_label.pack(anchor="w", pady=(5, 0))
        
        section4 = tk.Frame(content_frame, bg=COLORS["card_bg"], highlightbackground=COLORS["border"], highlightthickness=1, padx=20, pady=15)
        section4.pack(fill="x", pady=(0, 15))
        
        tk.Label(section4, text="4. Détails de la Réservation", font=FONTS["h2"], fg=COLORS["accent"], bg=COLORS["card_bg"]).pack(anchor="w", pady=(0, 10))
        
        tk.Label(section4, text="Type de paiement *", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["card_bg"]).pack(anchor="w", pady=(0, 5))
        payment_combo = ttk.Combobox(section4, state="readonly", width=40)
        payment_values = [f"{pt['id']} - {pt['name']}" for pt in self.payment_types]
        payment_combo['values'] = payment_values
        payment_combo.pack(fill="x", pady=(0, 15))
        if self.reservation:
            payment_combo.set(f"{self.reservation.payment_type_id} - {[pt['name'] for pt in self.payment_types if pt['id'] == self.reservation.payment_type_id][0]}")
        self.payment_combo = payment_combo
        
        tk.Label(section4, text="Taille du groupe *", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["card_bg"]).pack(anchor="w", pady=(0, 5))
        self.size_entry = tk.Entry(section4, font=FONTS["body"], width=40)
        self.size_entry.pack(fill="x", pady=(0, 5))
        if self.reservation:
            self.size_entry.insert(0, str(self.reservation.size_group))
        
        self.capacity_warning_label = tk.Label(section4, text="",
                                                font=FONTS["small"], fg=COLORS["danger"], bg=COLORS["card_bg"])
        self.capacity_warning_label.pack(anchor="w", pady=(0, 15))
        self.size_entry.bind("<KeyRelease>", lambda e: self.check_capacity())
        
        self.paid_var = tk.BooleanVar(value=self.reservation.status_payment if self.reservation else False)
        paid_check = tk.Checkbutton(section4, text="Paiement effectué", variable=self.paid_var,
                                    font=FONTS["body"], fg=COLORS["text_primary"], bg=COLORS["card_bg"])
        paid_check.pack(anchor="w", pady=(0, 10))
        
        self.price_frame = tk.Frame(section4, bg=COLORS["success"], padx=15, pady=10)
        self.price_frame.pack(fill="x")
        self.price_label = tk.Label(self.price_frame, text="Prix estimé: -", 
                                    font=("Segoe UI", 14, "bold"), fg="white", bg=COLORS["success"])
        self.price_label.pack(anchor="w")
        
        if self.reservation:
            client = next((c for c in self.clients if c.id == self.reservation.client_id), None)
            if client:
                self.client_search.set_selected(client)
                self.on_client_select(client)
            espace = next((e for e in self.espaces if e.id == self.reservation.espace_id), None)
            if espace:
                self.espace_search.set_selected(espace)
                self.on_espace_select(espace)
        
        self.update_price()
        self.check_capacity()
        
        buttons_frame = tk.Frame(content_frame, bg=COLORS["bg"])
        buttons_frame.pack(fill="x", pady=(20, 0))
        
        self.save_btn = tk.Button(buttons_frame, text="Enregistrer", bg=COLORS["success"], fg="white",
                            font=("Segoe UI", 10, "bold"), relief="flat", padx=20, pady=8,
                            cursor="hand2", command=self.save)
        self.save_btn.pack(side="right", padx=5)
        
        cancel_btn = tk.Button(buttons_frame, text="Annuler", bg=COLORS["header_bg"], fg=COLORS["text_primary"],
                               font=("Segoe UI", 10), relief="solid", borderwidth=1, padx=20, pady=8,
                               cursor="hand2", command=self.dialog.destroy)
        cancel_btn.pack(side="right", padx=5)
        
    def filter_espaces(self):
        capacity_filter = self.capacity_var.get().strip()
        type_filter = self.type_var.get()
        
        filtered = []
        for espace in self.all_espaces:
            if not espace.available:
                continue
                
            if capacity_filter:
                try:
                    min_cap = int(capacity_filter)
                    if espace.capacity < min_cap:
                        continue
                except:
                    pass
            
            if type_filter != "Tous":
                type_id = int(type_filter.split(" - ")[0])
                if espace.espace_type_id != type_id:
                    continue
            
            filtered.append(espace)
        
        self.espace_search.items = filtered
        self.espace_search.update_listbox()
        
        if self.selected_espace and self.selected_espace not in filtered:
            self.selected_espace = None
            self.espace_info_label.config(text="Aucune salle sélectionnée")
            self.availability_label.config(text="")
        
    def on_client_select(self, client):
        self.selected_client = client
        self.client_info_label.config(text=f"✓ {client.name} {client.surname} | {client.email} | {client.phone}")
        if hasattr(self, 'price_label'):
            self.update_price()
        
    def on_espace_select(self, espace):
        self.selected_espace = espace
        type_name = next((t.name for t in self.espace_types if t.type_id == espace.espace_type_id), "N/A")
        info_text = f"✓ {espace.name} | Type: {type_name} | Capacité: {espace.capacity} | {espace.location or 'N/A'} | {espace.price_per_hour:.2f}€/h"
        self.espace_info_label.config(text=info_text)
        self.check_availability()
        if hasattr(self, 'price_label'):
            self.update_price()
        if hasattr(self, 'capacity_warning_label'):
            self.check_capacity()
        
    def check_availability(self):
        if not self.selected_espace:
            self.availability_label.config(text="")
            return
            
        try:
            start = self.start_picker.get_datetime()
            end = self.end_picker.get_datetime()
            
            if start >= end:
                self.availability_label.config(text="")
                return
                
            start_str = self.start_picker.get_datetime_string()
            end_str = self.end_picker.get_datetime_string()
            
            if self.check_availability_callback:
                is_available = self.check_availability_callback(
                    self.selected_espace.id, 
                    start_str, 
                    end_str,
                    self.reservation.id if self.reservation else None
                )
                
                if is_available:
                    self.availability_label.config(text="✓ Salle disponible pour cette période", fg=COLORS["success"])
                else:
                    self.availability_label.config(text="⚠ Salle non disponible pour cette période", fg=COLORS["danger"])
            else:
                self.availability_label.config(text="")
        except:
            self.availability_label.config(text="")
            
    def update_duration(self):
        try:
            self.start_picker.update_datetime()
            self.end_picker.update_datetime()
            start = self.start_picker.get_datetime()
            end = self.end_picker.get_datetime()
            duration = end - start
            
            if duration.total_seconds() < 0:
                self.duration_label.config(text="⚠ La date de fin doit être après la date de début", fg=COLORS["danger"])
            else:
                total_seconds = duration.total_seconds()
                hours = int(total_seconds / 3600)
                minutes = int((total_seconds % 3600) / 60)
                self.duration_label.config(text=f"Durée: {hours}h {minutes}m", fg=COLORS["text_primary"])
                self.update_price()
                self.check_availability()
        except Exception as e:
            self.duration_label.config(text="Durée: -", fg=COLORS["text_primary"])
            
    def check_capacity(self):
        if not hasattr(self, 'capacity_warning_label'):
            return
        if not self.selected_espace:
            self.capacity_warning_label.config(text="")
            return
        
        try:
            size_text = self.size_entry.get().strip()
            if not size_text:
                self.capacity_warning_label.config(text="")
                return
            
            size_group = int(size_text)
            if size_group <= 0:
                self.capacity_warning_label.config(text="⚠ La taille du groupe doit être supérieure à 0", fg=COLORS["danger"])
                return
            
            if size_group > self.selected_espace.capacity:
                self.capacity_warning_label.config(
                    text=f"⚠ Attention : Le groupe ({size_group}) dépasse la capacité de la salle ({self.selected_espace.capacity})", 
                    fg=COLORS["danger"]
                )
            else:
                self.capacity_warning_label.config(text="")
        except ValueError:
            self.capacity_warning_label.config(text="⚠ Veuillez entrer un nombre valide", fg=COLORS["danger"])
        except Exception:
            self.capacity_warning_label.config(text="")
    
    def update_price(self):
        if not hasattr(self, 'price_label'):
            return
        if self.selected_espace:
            try:
                self.start_picker.update_datetime()
                self.end_picker.update_datetime()
                start = self.start_picker.get_datetime()
                end = self.end_picker.get_datetime()
                
                if start and end and end > start:
                    duration_hours = (end - start).total_seconds() / 3600
                    if duration_hours > 0:
                        price = duration_hours * self.selected_espace.price_per_hour
                        self.price_label.config(text=f"Prix estimé: {price:.2f} €")
                    else:
                        self.price_label.config(text="Prix estimé: -")
                else:
                    self.price_label.config(text="Prix estimé: -")
            except Exception as e:
                self.price_label.config(text="Prix estimé: -")
        else:
            self.price_label.config(text="Prix estimé: -")
            
    def save(self):
        try:
            if not self.selected_client:
                messagebox.showerror("Erreur", "Veuillez sélectionner un client")
                return
                
            if not self.selected_espace:
                messagebox.showerror("Erreur", "Veuillez sélectionner une salle")
                return
                
            timestamp_start = self.start_picker.get_datetime_string()
            timestamp_end = self.end_picker.get_datetime_string()
            
            if datetime.strptime(timestamp_start, "%Y-%m-%d %H:%M:%S") >= datetime.strptime(timestamp_end, "%Y-%m-%d %H:%M:%S"):
                messagebox.showerror("Erreur", "La date de fin doit être après la date de début")
                return
            
            if self.check_availability_callback:
                is_available = self.check_availability_callback(
                    self.selected_espace.id,
                    timestamp_start,
                    timestamp_end,
                    self.reservation.id if self.reservation else None
                )
                if not is_available:
                    result = messagebox.askyesno("Conflit", "Cette salle n'est pas disponible pour cette période. Voulez-vous continuer quand même ?")
                    if not result:
                        return
            
            payment_str = self.payment_combo.get()
            if not payment_str:
                messagebox.showerror("Erreur", "Le type de paiement est obligatoire")
                return
            payment_type_id = int(payment_str.split(" - ")[0])
            
            size_text = self.size_entry.get().strip()
            if not size_text:
                messagebox.showerror("Erreur", "La taille du groupe est obligatoire")
                return
            
            try:
                size_group = int(size_text)
            except ValueError:
                messagebox.showerror("Erreur", "La taille du groupe doit être un nombre valide")
                return
                
            if size_group <= 0:
                messagebox.showerror("Erreur", "La taille du groupe doit être supérieure à 0")
                return
                
            if size_group > self.selected_espace.capacity:
                result = messagebox.askyesno(
                    "Capacité dépassée", 
                    f"⚠ Attention : Le groupe ({size_group} personnes) dépasse la capacité maximale de la salle ({self.selected_espace.capacity} personnes).\n\nVoulez-vous continuer quand même ?",
                    icon="warning"
                )
                if not result:
                    return
            
            status_payment = self.paid_var.get()
            
            result_data = {
                'client_id': self.selected_client.id,
                'espace_id': self.selected_espace.id,
                'timestamp_start': timestamp_start,
                'timestamp_end': timestamp_end,
                'payment_type_id': payment_type_id,
                'size_group': size_group,
                'status_payment': status_payment
            }
            
            self.dialog.result = result_data
            self.dialog.destroy()
            
        except ValueError as e:
            messagebox.showerror("Erreur", f"Valeur invalide: {str(e)}")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur: {str(e)}")
            
    def show(self):
        self.dialog.wait_window()
        return getattr(self.dialog, 'result', None)
