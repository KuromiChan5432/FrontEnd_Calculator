from api import solve, ApiError
from view_widgets import MainWidgets
import tkinter as tk


class MainHandlers:
    def __init__(self, main_widgets: MainWidgets):
        self.main_widgets = main_widgets

    def get_input(self):
        text = self.main_widgets.get_entry_text()
        try:
            answer = solve(text)
        except ApiError as e:
            print(e)
            self.main_widgets.answer_lbl.config(text=e.message)
            print(e.response)
        else:
            # записываем ответ в label ответа
            self.main_widgets.answer_lbl.config(text=answer['result'])
            print('ответ от api',answer['result'])
            return answer

    def clear(self):
        return self.main_widgets.ent.delete(0, tk.END)


