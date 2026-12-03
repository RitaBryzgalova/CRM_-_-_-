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
	status VARCHAR(255)
)
''')


def add_order():
	''' Добавление заявки в базу данных'''
	with sqlite3.connect('service.db'):
		c.execute('''INSERT INTO orders (full_name,number,date,type_device,model,description,status) 
	   VALUES (?,?,?,?,?,?,?),(full_name,number,date,type_device,model,description,status)''')
		



conn.commit()
conn.close()

