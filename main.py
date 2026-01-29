from views.view import View
from controllers.controller import Controller
from database import Database

def main():
    db = Database()
    db.setup()  # Initialiser la base de données si nécessaire

    view = View()
    controller = Controller(db.get_connection())
    view.set_controller(controller)
    view.mainloop()

if __name__ == "__main__":
    main()
