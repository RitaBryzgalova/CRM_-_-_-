import sqlite3
from tkinter import COMMAND
import design
import lib

def login_click():
    ''' Переход с экрана авторизации на главный экран и проверка пароля '''
    data = design.entry_login_pass.get()
    if lib.check_password(data):
        design.entry_login_pass.delete(0, "end")
        design.show_frame(design.frame_menu)
    else:
        design.show_error_window("Ошибка! Пароль неверный")
design.btn_login.config(command=login_click)

def reteurn_to_login():
    ''' выход на экран авторизации '''
    design.show_frame(design.frame_login)
design.btn_logout.config(command=reteurn_to_login)

def in_settings():
    ''' войти в настройки '''
    design.show_frame(design.frame_settings)
design.btn_goto_settings.config(command= in_settings)

def out_settings():
    ''' выход на главный экран '''
    design.show_frame(design.frame_menu)
design.btn_settings_back.config(command = out_settings)
design.btn_create_back.config(command= out_settings)

def show_new_order():
    ''' создать новую заявку '''
    design.show_frame(design.frame_create)
design.btn_goto_create.config(command=show_new_order)

def order_to_bd():
    ''' Отправка заявки в бд '''
    if lib.correct_data():
        design.btn_create_submit.config(command=lib.add_order)
        design.show_frame(design.frame_confirmation_order)

design.btn_create_submit.config(command=order_to_bd)


def job_to_order():
    ''' Работа с заявками '''
    design.show_frame(design.frame_bd)
design.btn_goto_db.config(command=job_to_order)



def new_password():
    ''' Смена пароля '''
    design.show_frame(design.frame_change_pass)
    design.btn_cp_save.config(command=lib.changes_password)
design.btn_goto_change_pass.config(command=new_password)#вызов функуии смены пароля



def return_to_change_password():
    ''' Возврат к изменению пароля из окна ошибки неправильно введенных данных '''
    design.show_frame(design.frame_change_pass)
design.btn_settings_back.config(command=return_to_change_password)

design.root.mainloop()