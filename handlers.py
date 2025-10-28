from api import solve, ApiError
from view_widgets import MainWidgets
import tkinter as tk


class MainHandlers:
    def __init__(self, main_widgets: MainWidgets):
        self.main_widgets = main_widgets

    def get_input(self):
        text = self.main_widgets.get_entry_text()
        if not text:
            self.main_widgets.answer_lbl.config(text='Поле ввода пустое')
            return None

        # TODO проверка, что text не пустой. Если пустой - предупредить пользователя (подсветить поле ввода красным ободком)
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

    def delete_last(self):
        return  self.main_widgets.ent.delete(len(self.main_widgets.get_entry_text()) - 1, tk.END)






