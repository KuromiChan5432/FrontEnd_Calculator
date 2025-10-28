import tkinter as tk

class MainWidgets:
    def __init__(self, parent):
        from handlers import MainHandlers

        self.controller = MainHandlers(self)
        self.parent = parent
        self.lbl = None
        self.answer_lbl = MainHandlers(self)
        self.btn = None
        self.btn_clear = None
        self.btn_delete = None
        self.ent = None
        self.ent_delete = None
        self.create_window()

    def create_window(self):
        self.lbl = tk.Label(
            self.parent,
            text='Введите квадратное уравнение'
        )
        self.lbl.pack()

        self.btn = tk.Button(
            self.parent,
            text='решить',
            command=self.controller.get_input
        )
        self.btn.pack()

        self.btn_clear = tk.Button(
        self.parent,
        text = 'Очистить',
        command = self.controller.clear
        )
        self.btn_clear.pack()

        self.btn_delete = tk.Button(
            self.parent,
            text= '⬅️',
            command = self.controller.delete_last
        )
        self.btn_delete.pack()

        self.ent = tk.Entry(self.parent)
        self.ent.pack()

        self.answer_lbl = tk.Label(
            self.parent, text = 'ответ'
        )
        self.answer_lbl.pack()
    def get_entry_text(self):
        return self.ent.get()


