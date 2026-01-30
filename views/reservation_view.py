import tkinter as tk
from tkinter import ttk, messagebox
from views.home_view import COLORS, FONTS
from views.reservation_dialog import ReservationDialog
from dao.reservation_dao import ReservationSorted
from datetime import datetime

class ReservationView(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master, bg=COLORS["bg"])
        self.pack(fill=tk.BOTH, expand=True)
        self.current_page = 1
        self.items_per_page = 15
        self.sort_by = ReservationSorted.ID_ASC
        self.total_count = 0
        self.clients = []
        self.espaces = []
        self.payment_types = []
        self.column_widths = [50, 150, 150, 150, 150, 120, 100, 100, 200]
        self.column_anchors = ["w", "w", "w", "w", "w", "w", "w", "w", "w"]
        self.create_layout()

    def create_layout(self):
        header = tk.Frame(self, bg=COLORS["header_bg"], height=80, padx=30)
        header.pack(fill="x", side="top")
        
        title_label = tk.Label(header, text="Gestion des Réservations", font=FONTS["h1"], fg=COLORS["text_primary"], bg=COLORS["header_bg"])
        title_label.pack(side="left", pady=20)

        header_controls = tk.Frame(header, bg=COLORS["header_bg"])
        header_controls.pack(side="right", pady=20)

        add_btn = tk.Button(header_controls, text="+ Nouvelle Réservation", bg=COLORS["success"], fg="white", 
                            font=("Segoe UI", 10, "bold"), relief="flat", padx=15, pady=5,
                            cursor="hand2", command=self.show_add_dialog)
        add_btn.pack(side="left", padx=5)

        refresh_btn = tk.Button(header_controls, text="Actualiser", bg=COLORS["accent"], fg="white", 
                                font=("Segoe UI", 9, "bold"), relief="flat", padx=15, pady=5,
                                cursor="hand2", command=self.refresh_data)
        refresh_btn.pack(side="left", padx=5)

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

        table_container = tk.Frame(content, bg=COLORS["card_bg"], highlightbackground=COLORS["border"], highlightthickness=1)
        table_container.pack(fill="both", expand=True)

        table_header = tk.Frame(table_container, bg=COLORS["card_bg"], padx=15, pady=10)
        table_header.pack(fill="x")

        self.table_frame = tk.Frame(table_container, bg=COLORS["card_bg"])
        self.table_frame.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        self.create_table()

        pagination_frame = tk.Frame(content, bg=COLORS["bg"])
        pagination_frame.pack(fill="x", pady=(20, 0))

        self.page_info_label = tk.Label(pagination_frame, text="", font=FONTS["body"], fg=COLORS["text_secondary"], bg=COLORS["bg"])
        self.page_info_label.pack(side="left")

        pagination_controls = tk.Frame(pagination_frame, bg=COLORS["bg"])
        pagination_controls.pack(side="right")

        self.first_btn = tk.Button(pagination_controls, text="⏮ Premier", bg=COLORS["header_bg"], fg=COLORS["text_primary"],
                                    font=("Segoe UI", 9), relief="solid", borderwidth=1, padx=10, pady=5,
                                    cursor="hand2", command=self.first_page)
        self.first_btn.pack(side="left", padx=5)

        self.prev_btn = tk.Button(pagination_controls, text="◀ Précédent", bg=COLORS["header_bg"], fg=COLORS["text_primary"],
                                   font=("Segoe UI", 9), relief="solid", borderwidth=1, padx=10, pady=5,
                                   cursor="hand2", command=self.prev_page)
        self.prev_btn.pack(side="left", padx=5)

        self.next_btn = tk.Button(pagination_controls, text="Suivant ▶", bg=COLORS["header_bg"], fg=COLORS["text_primary"],
                                   font=("Segoe UI", 9), relief="solid", borderwidth=1, padx=10, pady=5,
                                   cursor="hand2", command=self.next_page)
        self.next_btn.pack(side="left", padx=5)

        self.last_btn = tk.Button(pagination_controls, text="Dernier ⏭", bg=COLORS["header_bg"], fg=COLORS["text_primary"],
                                   font=("Segoe UI", 9), relief="solid", borderwidth=1, padx=10, pady=5,
                                   cursor="hand2", command=self.last_page)
        self.last_btn.pack(side="left", padx=5)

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

    def create_table(self):
        for widget in self.table_frame.winfo_children():
            widget.destroy()

        headers = ["ID", "Client", "Espace", "Date début", "Date fin", "Type paiement", "Taille groupe", "Payé", "Actions"]
        header_frame = tk.Frame(self.table_frame, bg=COLORS["accent_light"])
        header_frame.pack(fill="x", pady=(0, 2))
        self.header_frame = header_frame
        
        for i, (header, width, anchor) in enumerate(zip(headers, self.column_widths, self.column_anchors)):
            header_label = tk.Label(header_frame, text=header, font=("Segoe UI", 10, "bold"),
                                    fg=COLORS["accent"], bg=COLORS["accent_light"], anchor=anchor, width=width//8)
            header_label.grid(row=0, column=i, padx=5, pady=8, sticky="ew")
            
            if header != "Actions":
                header_label.bind("<Button-1>", lambda e, h=header: self.sort_by_header(h))
                header_label.config(cursor="hand2")
        
        for i in range(len(headers)):
            header_frame.grid_columnconfigure(i, minsize=self.column_widths[i], weight=0)

    def sort_by_header(self, header):
        header_to_enum_map = {
            "ID": (ReservationSorted.ID_ASC, ReservationSorted.ID_DESC),
            "Client": (ReservationSorted.CLIENT_ASC, ReservationSorted.CLIENT_DESC),
            "Espace": (ReservationSorted.ESPACE_ASC, ReservationSorted.ESPACE_DESC),
            "Date début": (ReservationSorted.START_TIMESTAMP_ASC, ReservationSorted.START_TIMESTAMP_DESC),
            "Date fin": (ReservationSorted.END_TIMESTAMP_ASC, ReservationSorted.END_TIMESTAMP_DESC),
            "Type paiement": (ReservationSorted.PAYMENT_TYPE_ASC, ReservationSorted.PAYMENT_TYPE_DESC),
            "Taille groupe": (ReservationSorted.SIZE_GROUP_ASC, ReservationSorted.SIZE_GROUP_DESC),
            "Payé": (ReservationSorted.PAYMENT_STATUS_ASC, ReservationSorted.PAYMENT_STATUS_DESC)
        }
        
        if header in header_to_enum_map:
            asc_enum, desc_enum = header_to_enum_map[header]
            
            if self.sort_by == asc_enum:
                self.sort_by = desc_enum
            else:
                self.sort_by = asc_enum
        
        self.current_page = 1
        self.refresh_data()

    def set_data(self, reservations, clients, espaces, payment_types, total_count):
        self.clients = clients
        self.espaces = espaces
        self.payment_types = payment_types
        self.total_count = total_count
        self.espace_types = []
        self.update_table_with_data(reservations)
        self.update_pagination()
        
    def set_espace_types(self, espace_types):
        self.espace_types = espace_types

    def update_table_with_data(self, reservations):
        if not hasattr(self, 'header_frame'):
            self.create_table()
        
        children = list(self.table_frame.winfo_children())
        
        for widget in children:
            if widget != self.header_frame:
                widget.destroy()

        if not reservations:
            no_data_frame = tk.Frame(self.table_frame, bg=COLORS["card_bg"])
            no_data_frame.pack(fill="x", pady=20)
            tk.Label(no_data_frame, text="Aucune réservation trouvée", font=FONTS["body"], 
                    fg=COLORS["text_secondary"], bg=COLORS["card_bg"]).pack(pady=20)
            return

        client_dict = {c.id: f"{c.name} {c.surname}" for c in self.clients}
        espace_dict = {e.id: e.name for e in self.espaces}
        payment_dict = {pt['id']: pt['name'] for pt in self.payment_types}

        for idx, reservation in enumerate(reservations):
            row_frame = tk.Frame(self.table_frame, bg=COLORS["card_bg"] if idx % 2 == 0 else COLORS["bg"])
            row_frame.pack(fill="x", pady=1)

            start_date = reservation.timestamp_start[:16] if reservation.timestamp_start else ""
            end_date = reservation.timestamp_end[:16] if reservation.timestamp_end else ""
            
            values = [
                str(reservation.id),
                client_dict.get(reservation.client_id, "N/A"),
                espace_dict.get(reservation.espace_id, "N/A"),
                start_date,
                end_date,
                payment_dict.get(reservation.payment_type_id, "N/A"),
                str(reservation.size_group),
                "Oui" if reservation.status_payment else "Non"
            ]

            for i, (value, width, anchor) in enumerate(zip(values, self.column_widths[:8], self.column_anchors[:8])):
                cell_label = tk.Label(row_frame, text=str(value), font=FONTS["body"],
                                      fg=COLORS["text_primary"], bg=row_frame.cget("bg"), anchor=anchor, width=width//8)
                cell_label.grid(row=0, column=i, padx=5, pady=8, sticky="ew")

            actions_frame = tk.Frame(row_frame, bg=row_frame.cget("bg"))
            actions_frame.grid(row=0, column=8, padx=5, pady=8, sticky="w")

            edit_btn = tk.Button(actions_frame, text="Modifier", bg=COLORS["accent"], fg="white",
                                font=("Segoe UI", 8), relief="flat", padx=10, pady=3, width=10,
                                cursor="hand2", command=lambda r=reservation: self.show_edit_dialog(r))
            edit_btn.pack(side="left", padx=2)

            delete_btn = tk.Button(actions_frame, text="Supprimer", bg=COLORS["danger"], fg="white",
                                  font=("Segoe UI", 8), relief="flat", padx=10, pady=3, width=10,
                                  cursor="hand2", command=lambda r=reservation: self.confirm_delete(r))
            delete_btn.pack(side="left", padx=2)
            
            for i in range(9):
                row_frame.grid_columnconfigure(i, minsize=self.column_widths[i], weight=0)

    def update_pagination(self):
        total_pages = (self.total_count + self.items_per_page - 1) // self.items_per_page
        self.page_info_label.config(text=f"Page {self.current_page} sur {total_pages} ({self.total_count} réservations)")
        
        self.first_btn.config(state="normal" if self.current_page > 1 else "disabled")
        self.prev_btn.config(state="normal" if self.current_page > 1 else "disabled")
        self.next_btn.config(state="normal" if self.current_page < total_pages else "disabled")
        self.last_btn.config(state="normal" if self.current_page < total_pages else "disabled")

    def first_page(self):
        if self.current_page > 1:
            self.current_page = 1
            self.refresh_data()

    def prev_page(self):
        if self.current_page > 1:
            self.current_page -= 1
            self.refresh_data()

    def next_page(self):
        total_pages = (self.total_count + self.items_per_page - 1) // self.items_per_page
        if self.current_page < total_pages:
            self.current_page += 1
            self.refresh_data()

    def last_page(self):
        total_pages = (self.total_count + self.items_per_page - 1) // self.items_per_page
        if self.current_page < total_pages:
            self.current_page = total_pages
            self.refresh_data()

    def refresh_data(self):
        if hasattr(self, 'load_command') and self.load_command:
            self.load_command(self.current_page, self.items_per_page, self.sort_by)

    def show_add_dialog(self):
        self.show_reservation_dialog_improved(None)

    def show_edit_dialog(self, reservation):
        self.show_reservation_dialog_improved(reservation)

    def show_reservation_dialog_improved(self, reservation=None):
        check_availability = None
        if hasattr(self, 'check_availability_command') and self.check_availability_command:
            check_availability = self.check_availability_command
            
        dialog = ReservationDialog(
            self.master,
            self.clients,
            self.espaces,
            self.espace_types,
            self.payment_types,
            reservation,
            check_availability
        )
        
        result = dialog.show()
        
        if result:
            if reservation:
                if hasattr(self, 'update_command') and self.update_command:
                    self.update_command(
                        reservation.id,
                        result['client_id'],
                        result['espace_id'],
                        result['timestamp_start'],
                        result['timestamp_end'],
                        result['payment_type_id'],
                        result['size_group'],
                        result['status_payment']
                    )
            else:
                if hasattr(self, 'create_command') and self.create_command:
                    self.create_command(
                        result['client_id'],
                        result['espace_id'],
                        result['timestamp_start'],
                        result['timestamp_end'],
                        result['payment_type_id'],
                        result['size_group'],
                        result['status_payment']
                    )
            self.refresh_data()

    def show_reservation_dialog(self, reservation=None):
        dialog = tk.Toplevel(self)
        dialog.title("Nouvelle Réservation" if reservation is None else "Modifier la Réservation")
        dialog.geometry("550x600")
        dialog.minsize(500, 550)
        dialog.configure(bg=COLORS["bg"])
        dialog.transient(self.master)
        dialog.grab_set()

        content_frame = tk.Frame(dialog, bg=COLORS["bg"], padx=30, pady=20)
        content_frame.pack(fill="both", expand=True)

        tk.Label(content_frame, text="Client *", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        client_combo = ttk.Combobox(content_frame, state="readonly", width=40)
        client_values = [f"{c.id} - {c.name} {c.surname}" for c in self.clients]
        client_combo['values'] = client_values
        client_combo.pack(fill="x", pady=(0, 15))
        if reservation:
            client_combo.set(f"{reservation.client_id} - {[f'{c.name} {c.surname}' for c in self.clients if c.id == reservation.client_id][0]}")

        tk.Label(content_frame, text="Espace *", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        espace_combo = ttk.Combobox(content_frame, state="readonly", width=40)
        espace_values = [f"{e.id} - {e.name}" for e in self.espaces]
        espace_combo['values'] = espace_values
        espace_combo.pack(fill="x", pady=(0, 15))
        if reservation:
            espace_combo.set(f"{reservation.espace_id} - {[e.name for e in self.espaces if e.id == reservation.espace_id][0]}")

        tk.Label(content_frame, text="Date et heure début * (YYYY-MM-DD HH:MM)", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        start_entry = tk.Entry(content_frame, font=FONTS["body"], width=40)
        start_entry.pack(fill="x", pady=(0, 15))
        if reservation:
            start_entry.insert(0, reservation.timestamp_start[:16] if reservation.timestamp_start else "")

        tk.Label(content_frame, text="Date et heure fin * (YYYY-MM-DD HH:MM)", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        end_entry = tk.Entry(content_frame, font=FONTS["body"], width=40)
        end_entry.pack(fill="x", pady=(0, 15))
        if reservation:
            end_entry.insert(0, reservation.timestamp_end[:16] if reservation.timestamp_end else "")

        tk.Label(content_frame, text="Type de paiement *", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        payment_combo = ttk.Combobox(content_frame, state="readonly", width=40)
        payment_values = [f"{pt['id']} - {pt['name']}" for pt in self.payment_types]
        payment_combo['values'] = payment_values
        payment_combo.pack(fill="x", pady=(0, 15))
        if reservation:
            payment_combo.set(f"{reservation.payment_type_id} - {[pt['name'] for pt in self.payment_types if pt['id'] == reservation.payment_type_id][0]}")

        tk.Label(content_frame, text="Taille du groupe *", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        size_entry = tk.Entry(content_frame, font=FONTS["body"], width=40)
        size_entry.pack(fill="x", pady=(0, 15))
        if reservation:
            size_entry.insert(0, str(reservation.size_group))

        paid_var = tk.BooleanVar(value=reservation.status_payment if reservation else False)
        paid_check = tk.Checkbutton(content_frame, text="Paiement effectué", variable=paid_var,
                                    font=FONTS["body"], fg=COLORS["text_primary"], bg=COLORS["bg"])
        paid_check.pack(anchor="w", pady=(0, 20))

        buttons_frame = tk.Frame(content_frame, bg=COLORS["bg"])
        buttons_frame.pack(fill="x")

        def save():
            try:
                client_str = client_combo.get()
                if not client_str:
                    messagebox.showerror("Erreur", "Le client est obligatoire")
                    return
                client_id = int(client_str.split(" - ")[0])

                espace_str = espace_combo.get()
                if not espace_str:
                    messagebox.showerror("Erreur", "L'espace est obligatoire")
                    return
                espace_id = int(espace_str.split(" - ")[0])

                timestamp_start = start_entry.get().strip()
                if not timestamp_start:
                    messagebox.showerror("Erreur", "La date de début est obligatoire")
                    return
                if len(timestamp_start) == 16:
                    timestamp_start += ":00"

                timestamp_end = end_entry.get().strip()
                if not timestamp_end:
                    messagebox.showerror("Erreur", "La date de fin est obligatoire")
                    return
                if len(timestamp_end) == 16:
                    timestamp_end += ":00"

                payment_str = payment_combo.get()
                if not payment_str:
                    messagebox.showerror("Erreur", "Le type de paiement est obligatoire")
                    return
                payment_type_id = int(payment_str.split(" - ")[0])

                size_group = int(size_entry.get().strip())
                if size_group <= 0:
                    messagebox.showerror("Erreur", "La taille du groupe doit être supérieure à 0")
                    return

                status_payment = paid_var.get()

                if reservation:
                    if hasattr(self, 'update_command') and self.update_command:
                        self.update_command(reservation.id, client_id, espace_id, timestamp_start, timestamp_end, payment_type_id, size_group, status_payment)
                else:
                    if hasattr(self, 'create_command') and self.create_command:
                        self.create_command(client_id, espace_id, timestamp_start, timestamp_end, payment_type_id, size_group, status_payment)

                dialog.destroy()
                self.refresh_data()
            except ValueError as e:
                messagebox.showerror("Erreur", f"Valeur invalide: {str(e)}")
            except Exception as e:
                messagebox.showerror("Erreur", f"Erreur: {str(e)}")

        save_btn = tk.Button(buttons_frame, text="Enregistrer", bg=COLORS["success"], fg="white",
                            font=("Segoe UI", 10, "bold"), relief="flat", padx=20, pady=8,
                            cursor="hand2", command=save)
        save_btn.pack(side="right", padx=5)

        cancel_btn = tk.Button(buttons_frame, text="Annuler", bg=COLORS["header_bg"], fg=COLORS["text_primary"],
                               font=("Segoe UI", 10), relief="solid", borderwidth=1, padx=20, pady=8,
                               cursor="hand2", command=dialog.destroy)
        cancel_btn.pack(side="right", padx=5)

    def confirm_delete(self, reservation):
        result = messagebox.askyesno("Confirmation", f"Êtes-vous sûr de vouloir supprimer la réservation #{reservation.id} ?")
        if result:
            if hasattr(self, 'delete_command') and self.delete_command:
                self.delete_command(reservation.id)
                self.refresh_data()

    def set_load_command(self, command):
        self.load_command = command

    def set_create_command(self, command):
        self.create_command = command

    def set_update_command(self, command):
        self.update_command = command

    def set_delete_command(self, command):
        self.delete_command = command
        
    def set_check_availability_command(self, command):
        self.check_availability_command = command
