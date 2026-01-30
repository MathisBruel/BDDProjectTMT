from views.view import View
from controllers.controller import Controller
from database import Database

def main():
    db = Database()
    db.setup()  # Initialiser la base de données si nécessaire

    view = View()
    controller = Controller(db.get_connection())
    
    # Liaison bidirectionnelle
    view.set_controller(controller)
    controller.set_view(view)
    
    # Charger les données initiales si la vue est prête
    view.refresh_current_view()
    
    view.mainloop()

if __name__ == "__main__":
    main()
