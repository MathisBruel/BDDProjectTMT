import tkinter as tk
from tkinter import ttk, messagebox
from views.home_view import COLORS, FONTS
from dao.client_dao import ClientSorted

class ClientView(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master, bg=COLORS["bg"])
        self.pack(fill=tk.BOTH, expand=True)
        self.current_page = 1
        self.items_per_page = 15
        self.sort_by = ClientSorted.ID_ASC
        self.total_count = 0
        self.column_widths = [50, 120, 120, 180, 120, 250, 150, 200]
        self.column_anchors = ["w", "w", "w", "w", "w", "w", "w", "w"]
        self.create_layout()

    def create_layout(self):
        header = tk.Frame(self, bg=COLORS["header_bg"], height=80, padx=30)
        header.pack(fill="x", side="top")
        
        title_label = tk.Label(header, text="Gestion des Clients", font=FONTS["h1"], fg=COLORS["text_primary"], bg=COLORS["header_bg"])
        title_label.pack(side="left", pady=20)

        header_controls = tk.Frame(header, bg=COLORS["header_bg"])
        header_controls.pack(side="right", pady=20)

        add_btn = tk.Button(header_controls, text="+ Nouveau Client", bg=COLORS["success"], fg="white", 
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

        headers = ["ID", "Nom", "Prénom", "Email", "Téléphone", "Adresse", "Date création", "Actions"]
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
            "ID": (ClientSorted.ID_ASC, ClientSorted.ID_DESC),
            "Nom": (ClientSorted.NAME_ASC, ClientSorted.NAME_DESC),
            "Prénom": (ClientSorted.SURNAME_ASC, ClientSorted.SURNAME_DESC),
            "Email": (ClientSorted.EMAIL_ASC, ClientSorted.EMAIL_DESC),
            "Téléphone": (ClientSorted.PHONE_ASC, ClientSorted.PHONE_DESC),
            "Adresse": (ClientSorted.ADDRESS_ASC, ClientSorted.ADDRESS_DESC),
            "Date création": (ClientSorted.CREATED_AT_ASC, ClientSorted.CREATED_AT_DESC)
        }
        
        if header in header_to_enum_map:
            asc_enum, desc_enum = header_to_enum_map[header]
            
            if self.sort_by == asc_enum:
                self.sort_by = desc_enum
            else:
                self.sort_by = asc_enum
        
        self.current_page = 1
        self.refresh_data()

    def set_data(self, clients, total_count):
        self.total_count = total_count
        self.update_table_with_data(clients)
        self.update_pagination()

    def update_table_with_data(self, clients):
        if not hasattr(self, 'header_frame'):
            self.create_table()
        
        children = list(self.table_frame.winfo_children())
        
        for widget in children:
            if widget != self.header_frame:
                widget.destroy()

        if not clients:
            no_data_frame = tk.Frame(self.table_frame, bg=COLORS["card_bg"])
            no_data_frame.pack(fill="x", pady=20)
            tk.Label(no_data_frame, text="Aucun client trouvé", font=FONTS["body"], 
                    fg=COLORS["text_secondary"], bg=COLORS["card_bg"]).pack(pady=20)
            return

        for idx, client in enumerate(clients):
            row_frame = tk.Frame(self.table_frame, bg=COLORS["card_bg"] if idx % 2 == 0 else COLORS["bg"])
            row_frame.pack(fill="x", pady=1)

            created_at_str = client.created_at[:10] if client.created_at else ""
            
            values = [
                str(client.id),
                client.name,
                client.surname,
                client.email,
                client.phone,
                client.address,
                created_at_str
            ]

            for i, (value, width, anchor) in enumerate(zip(values, self.column_widths[:7], self.column_anchors[:7])):
                cell_label = tk.Label(row_frame, text=str(value), font=FONTS["body"],
                                      fg=COLORS["text_primary"], bg=row_frame.cget("bg"), anchor=anchor, width=width//8)
                cell_label.grid(row=0, column=i, padx=5, pady=8, sticky="ew")

            actions_frame = tk.Frame(row_frame, bg=row_frame.cget("bg"))
            actions_frame.grid(row=0, column=7, padx=5, pady=8, sticky="w")

            edit_btn = tk.Button(actions_frame, text="Modifier", bg=COLORS["accent"], fg="white",
                                font=("Segoe UI", 8), relief="flat", padx=10, pady=3, width=10,
                                cursor="hand2", command=lambda c=client: self.show_edit_dialog(c))
            edit_btn.pack(side="left", padx=2)

            delete_btn = tk.Button(actions_frame, text="Supprimer", bg=COLORS["danger"], fg="white",
                                  font=("Segoe UI", 8), relief="flat", padx=10, pady=3, width=10,
                                  cursor="hand2", command=lambda c=client: self.confirm_delete(c))
            delete_btn.pack(side="left", padx=2)
            
            for i in range(8):
                row_frame.grid_columnconfigure(i, minsize=self.column_widths[i], weight=0)

    def update_pagination(self):
        total_pages = (self.total_count + self.items_per_page - 1) // self.items_per_page
        self.page_info_label.config(text=f"Page {self.current_page} sur {total_pages} ({self.total_count} clients)")
        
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
        self.show_client_dialog(None)

    def show_edit_dialog(self, client):
        self.show_client_dialog(client)

    def show_client_dialog(self, client=None):
        dialog = tk.Toplevel(self)
        dialog.title("Nouveau Client" if client is None else "Modifier le Client")
        dialog.geometry("500x500")
        dialog.minsize(450, 450)
        dialog.configure(bg=COLORS["bg"])
        dialog.transient(self.master)
        dialog.grab_set()

        content_frame = tk.Frame(dialog, bg=COLORS["bg"], padx=30, pady=20)
        content_frame.pack(fill="both", expand=True)

        tk.Label(content_frame, text="Nom *", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        name_entry = tk.Entry(content_frame, font=FONTS["body"], width=40)
        name_entry.pack(fill="x", pady=(0, 15))
        if client:
            name_entry.insert(0, client.name)

        tk.Label(content_frame, text="Prénom *", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        surname_entry = tk.Entry(content_frame, font=FONTS["body"], width=40)
        surname_entry.pack(fill="x", pady=(0, 15))
        if client:
            surname_entry.insert(0, client.surname)

        tk.Label(content_frame, text="Email *", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        email_entry = tk.Entry(content_frame, font=FONTS["body"], width=40)
        email_entry.pack(fill="x", pady=(0, 15))
        if client:
            email_entry.insert(0, client.email)

        tk.Label(content_frame, text="Téléphone *", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        phone_entry = tk.Entry(content_frame, font=FONTS["body"], width=40)
        phone_entry.pack(fill="x", pady=(0, 15))
        if client:
            phone_entry.insert(0, client.phone)

        tk.Label(content_frame, text="Adresse *", font=FONTS["h3"], fg=COLORS["text_primary"], bg=COLORS["bg"]).pack(anchor="w", pady=(0, 5))
        address_entry = tk.Entry(content_frame, font=FONTS["body"], width=40)
        address_entry.pack(fill="x", pady=(0, 15))
        if client:
            address_entry.insert(0, client.address)

        buttons_frame = tk.Frame(content_frame, bg=COLORS["bg"])
        buttons_frame.pack(fill="x", pady=(20, 0))

        def save():
            try:
                name = name_entry.get().strip()
                surname = surname_entry.get().strip()
                email = email_entry.get().strip()
                phone = phone_entry.get().strip()
                address = address_entry.get().strip()

                if not name or not surname or not email or not phone or not address:
                    messagebox.showerror("Erreur", "Tous les champs sont obligatoires")
                    return

                if "@" not in email:
                    messagebox.showerror("Erreur", "Email invalide")
                    return

                if client:
                    if hasattr(self, 'update_command') and self.update_command:
                        self.update_command(client.id, name, surname, email, phone, address)
                else:
                    if hasattr(self, 'create_command') and self.create_command:
                        self.create_command(name, surname, email, phone, address)

                dialog.destroy()
                self.refresh_data()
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

    def confirm_delete(self, client):
        result = messagebox.askyesno("Confirmation", f"Êtes-vous sûr de vouloir supprimer le client '{client.name} {client.surname}' ?")
        if result:
            if hasattr(self, 'delete_command') and self.delete_command:
                self.delete_command(client.id)
                self.refresh_data()

    def set_load_command(self, command):
        self.load_command = command

    def set_create_command(self, command):
        self.create_command = command

    def set_update_command(self, command):
        self.update_command = command

    def set_delete_command(self, command):
        self.delete_command = command
