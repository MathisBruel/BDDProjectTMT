import tkinter as tk

class View(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Application MVC")
        self.geometry("800x600")
        self.controller = None
        
        # Scène vide (Frame principal)
        self.main_frame = tk.Frame(self, bg="white")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

    def set_controller(self, controller):
        self.controller = controller
