from http.client import FAILED_DEPENDENCY
import sqlite3
import smtplib
import design

conn = sqlite3.connect("service.db")
c = conn.cursor()

c.execute('''
	CREATE TABLE  IF NOT EXISTS settings(
	password VARCHAR(255) 
	)
''')

def check_password(password):
	''' проверка пароля на экране авторизации '''
	with sqlite3.connect("service.db") as conn:
		if conn.execute("SELECT COUNT(*) FROM settings").fetchone()[0] == 0:
			conn.execute("INSERT INTO settings (password) values ('1234')")
			conn.commit()
		row = conn.execute("SELECT password FROM settings").fetchone()
		if row[0] != password :
			return False
		else:
			return True




c.execute(''' CREATE TABLE IF NOT EXISTS orders (
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	full_name VARCHAR(255),
	number VARCHAR(255),
	date VARCHAR(255),
	type_device VARCHAR(255),
	model VARCHAR(255),
	description VARCHAR(255),
	status VARCHAR(255),
	price VARCHAR(255)
)
''')
c.close()


def add_order():
	''' Добавление заявки в базу данных'''
	with sqlite3.connect('service.db'):
		c.execute('''INSERT INTO orders (full_name,number,date,type_device,model,description,status) 
	   VALUES (?,?,?,?,?,?,?),(full_name,number,date,type_device,model,description,status)''')
		
def correct_data():
	''' Проверка корректности введенных данных в заполнении заявки'''
	if design.entry_cr_fio.get() == "":
		design.show_error_window("Ошибка! Поле ФИО не может быть пустым")
		return False
	elif design.entry_cr_phone.get() == "":
		design.show_error_window("Ошибка! Поле Телефон не может быть пустым")
		return False
	elif design.entry_cr_date.get() == "":
		design.show_error_window("Ошибка! Поле Дата не может быть пустым")
		return False
	elif design.entry_cr_email.get() == "":
		design.show_error_window("Ошибка! Поле Электронная почта не может быть пустым")
		return False
	elif design.entry_cr_type.get() == "":
		design.show_error_window("Ошибка! Поле Тип устройства не может быть пустым")
		return False
	elif design.entry_cr_model.get() == "":
		design.show_error_window("Ошибка! Поле Модель не может быть пустым")
		return False
	elif design.entry_cr_issue.get() == "":
		design.show_error_window("Ошибка! Поле Краткое описание проблемы не может быть пустым")
		return False
	else:
		return True
		

def changes_password():
	''' Смена пароля  '''	
	old = design.entry_old_pass.get()
	new = design.entry_new_pass.get()
	if check_password(old) and new != '':
		with sqlite3.connect("service.db") as conn:
			conn.execute('UPDATE settingns SET password values (?)', (new))
			c.commit()
			design.show_frame(design.frame_settings)
			return True
	else:
		design.show_frame(design.frame_changes_password_no)
		return False




