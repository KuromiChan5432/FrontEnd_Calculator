import tkinter as tk
from handlers import MainHandlers
from view_widgets import MainWidgets


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('Калькулятор уравнений')
        self.root.geometry('300x300')
        self.widgets = MainWidgets(self.root)
        self.handlers = MainHandlers(self.widgets)

    def run(self):
        self.root.mainloop()