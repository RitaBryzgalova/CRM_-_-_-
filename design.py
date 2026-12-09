import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title('Мобилочка — Ремонт техники')
root.geometry("950x550")


# Контейнер, в котором переключаются все экраны
container = tk.Frame(root)
container.pack(fill="both", expand=True)
container.grid_rowconfigure(0, weight=1)
container.grid_columnconfigure(0, weight=1)


def show_frame(frame):
    frame.tkraise()


def make_screen():
    f = ttk.Frame(container, padding=20)
    f.grid(row=0, column=0, sticky="nsew")
    return f


# --- Вспомогательные всплывающие окна (ошибки и закрытие заявки) ---
def show_error_window(text):
    win = tk.Toplevel(root)
    win.title("Ошибка")
    win.geometry("320x130")
    win.grab_set()
    ttk.Label(win, text=text, font=("Segoe UI", 11)).pack(pady=20)
    ttk.Button(win, text="Назад", command=win.destroy).pack()


def open_close_order_window(on_submit):
    win = tk.Toplevel(root)
    win.title("Закрытие заявки")
    win.geometry("420x220")
    win.grab_set()

    ttk.Label(win, text="Закрытие заявки", font=("Segoe UI", 13, "bold")).pack(pady=10)
    ttk.Label(win, text="Описание работы:").pack(anchor="w", padx=20)
    entry_work = tk.Text(win, width=45, height=4)
    entry_work.pack(padx=20, pady=5)

    btns = ttk.Frame(win)
    btns.pack(pady=10)
    ttk.Button(btns, text="Назад", command=win.destroy).pack(side="left", padx=10)
    ttk.Button(
        btns, text="Сменить статус на готово",
        command=lambda: on_submit(entry_work.get("1.0", "end-1c").strip(), win)
    ).pack(side="left", padx=10)


# --- 1. Окно авторизации ---
frame_login = make_screen()
ttk.Label(frame_login, text="Мобилочка", font=("Segoe UI", 22, "bold")).pack(pady=(80, 30))
f_pass = ttk.Frame(frame_login)
f_pass.pack()
ttk.Label(f_pass, text="Пароль:", font=("Segoe UI", 11)).pack(side="left", padx=10)
entry_login_pass = ttk.Entry(f_pass, width=25, show="*")
entry_login_pass.pack(side="left")
btn_login = ttk.Button(frame_login, text="Войти")
btn_login.pack(pady=20)


# --- 2. Главное меню ---
frame_menu = make_screen()
ttk.Label(frame_menu, text="МобилОчка", font=("Segoe UI", 22, "bold")).pack(pady=(50, 40))
f_menu_btns = ttk.Frame(frame_menu)
f_menu_btns.pack()
btn_goto_create = ttk.Button(f_menu_btns, text="Новая заявка", width=22)
btn_goto_create.grid(row=0, column=0, padx=20, pady=15, ipady=10)
btn_goto_db = ttk.Button(f_menu_btns, text="Работа с заявками", width=22)
btn_goto_db.grid(row=0, column=1, padx=20, pady=15, ipady=10)
btn_logout = ttk.Button(f_menu_btns, text="Выйти из системы", width=22)
btn_logout.grid(row=1, column=0, padx=20, pady=15)
btn_goto_settings = ttk.Button(f_menu_btns, text="Настройки", width=22)
btn_goto_settings.grid(row=1, column=1, padx=20, pady=15)


# --- 3. Настройки ---
frame_settings = make_screen()
ttk.Label(frame_settings, text="Настройки", font=("Segoe UI", 18, "bold")).pack(pady=30)
btn_goto_change_pass = ttk.Button(frame_settings, text="Смена пароля", width=22)
btn_goto_change_pass.pack(pady=15)
btn_settings_back = ttk.Button(frame_settings, text="Назад")
btn_settings_back.pack(pady=20)


# --- 4. Смена пароля ---
frame_change_pass = make_screen()
ttk.Label(frame_change_pass, text="Смена пароля", font=("Segoe UI", 18, "bold")).pack(pady=30)
f_cp = ttk.Frame(frame_change_pass)
f_cp.pack()
ttk.Label(f_cp, text="Старый пароль:").grid(row=0, column=0, sticky="w", pady=8, padx=5)
entry_old_pass = ttk.Entry(f_cp, width=25, show="*")
entry_old_pass.grid(row=0, column=1, pady=8)
ttk.Label(f_cp, text="Новый пароль:").grid(row=1, column=0, sticky="w", pady=8, padx=5)
entry_new_pass = ttk.Entry(f_cp, width=25, show="*")
entry_new_pass.grid(row=1, column=1, pady=8)
f_cp_btns = ttk.Frame(frame_change_pass)
f_cp_btns.pack(pady=20)
btn_cp_back = ttk.Button(f_cp_btns, text="Назад")
btn_cp_back.pack(side="left", padx=10)
btn_cp_save = ttk.Button(f_cp_btns, text="Готово")
btn_cp_save.pack(side="left", padx=10)


#Подтвержение смены пароля
frame_changes_password_ok = make_screen()
ttk.Label(frame_changes_password_ok, text="Подтверждение смены пароля", font=("Segoe UI", 18, "bold")).pack(pady=30)
btn_frame_confirmation_order = ttk.Button(frame_changes_password_ok, text="Готово", width=22)
btn_frame_confirmation_order.pack(pady=15)
btn_settings_back = ttk.Button(frame_changes_password_ok, text="Назад")
btn_settings_back.pack(pady=20)



#Ошибка подтверждение пароля
frame_changes_password_no = make_screen()
ttk.Label(frame_changes_password_no, text="Направильно введены данные", font=("Segoe UI", 18, "bold")).pack(pady=30)
btn_settings_back = ttk.Button(frame_changes_password_no, text="Назад")
btn_settings_back.pack(pady=10)

# --- 5. Создание заявки ---
frame_create = make_screen()
top_cr = ttk.Frame(frame_create)
top_cr.pack(fill="x", pady=(0, 20))
btn_create_back = ttk.Button(top_cr, text="Назад")
btn_create_back.pack(side="left")
ttk.Label(top_cr, text="Создание заявки", font=("Segoe UI", 16, "bold")).pack(side="left", padx=20)

f_cr = ttk.Frame(frame_create)
f_cr.pack(pady=10)
ttk.Label(f_cr, text="Контактные данные", font=("Segoe UI", 11, "bold")).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 10))

labels_row1 = [("ФИО:", 0), ("Телефон:", 1), ("Дата:", 2), ("Электронная почта:", 3)]
cr_entries = {}
for text, col in labels_row1:
    ttk.Label(f_cr, text=text).grid(row=1, column=col, sticky="w", padx=5)
    e = ttk.Entry(f_cr, width=22)
    e.grid(row=2, column=col, padx=5, pady=(0, 15))
    cr_entries[text] = e

labels_row2 = [("Тип устройства:", 0), ("Модель:", 1), ("Краткое описание проблемы:", 2)]
for text, col in labels_row2:
    ttk.Label(f_cr, text=text).grid(row=3, column=col, sticky="w", padx=5)
    w = 46 if col == 2 else 22
    e = ttk.Entry(f_cr, width=w)
    e.grid(row=4, column=col, columnspan=(2 if col == 2 else 1), padx=5, pady=(0, 20), sticky="w")
    cr_entries[text] = e

entry_cr_fio = cr_entries["ФИО:"]
entry_cr_phone = cr_entries["Телефон:"]
entry_cr_date = cr_entries["Дата:"]
entry_cr_email = cr_entries["Электронная почта:"]
entry_cr_type = cr_entries["Тип устройства:"]
entry_cr_model = cr_entries["Модель:"]
entry_cr_issue = cr_entries["Краткое описание проблемы:"]

btn_create_submit = ttk.Button(frame_create, text="Создать заявку", width=35)
btn_create_submit.pack(pady=15)

# Подтверждение создания заявки
frame_confirmation_order = make_screen()
ttk.Label(frame_confirmation_order, text="Подтверждение создания заявки", font=("Segoe UI", 18, "bold")).pack(pady=30)
btn_frame_confirmation_order = ttk.Button(frame_confirmation_order, text="Заявка создана", width=22)
btn_frame_confirmation_order.pack(pady=15)
btn_settings_back = ttk.Button(frame_confirmation_order, text="Назад")
btn_settings_back.pack(pady=20)

# --- Вспомогательный конструктор таблиц для Базы и Архива ---
CRITERIA = ["id", "ФИО", "телефон", "Дата", "тип устройства", "модель", "проблема", "статус", "Эл почта"]


def build_table_screen(title, has_archive_btn=False):
    screen = make_screen()
    top = ttk.Frame(screen)
    top.pack(fill="x", pady=(0, 10))
    btn_back = ttk.Button(top, text="Назад")
    btn_back.pack(side="left")
    ttk.Label(top, text=title, font=("Segoe UI", 16, "bold")).pack(side="left", padx=20)
    btn_arch = None
    if has_archive_btn:
        btn_arch = ttk.Button(top, text="Перейти в архив")
        btn_arch.pack(side="right")

    bar = ttk.Frame(screen)
    bar.pack(fill="x", pady=(0, 10))
    ttk.Label(bar, text="Поиск / сортировка по:").pack(side="left", padx=5)
    combo = ttk.Combobox(bar, values=CRITERIA, state="readonly", width=16)
    combo.current(0)
    combo.pack(side="left", padx=5)
    search_inp = ttk.Entry(bar, width=25)
    search_inp.pack(side="left", padx=5)
    btn_find = ttk.Button(bar, text="Найти")
    btn_find.pack(side="left", padx=5)
    btn_reset = ttk.Button(bar, text="Сброс")
    btn_reset.pack(side="left", padx=5)

    tree = ttk.Treeview(screen, columns=CRITERIA, show="headings", height=13)
    for c in CRITERIA:
        tree.heading(c, text=c)
        tree.column(c, width=40 if c == "id" else 95)
    tree.pack(fill="both", expand=True)

    bot = ttk.Frame(screen, padding=(0, 10))
    bot.pack(fill="x")
    btn_report = ttk.Button(bot, text="Посмотреть отчёт (Word)")
    btn_report.pack(side="left", padx=5)
    btn_close_order = None
    if has_archive_btn:
        btn_close_order = ttk.Button(bot, text="Закрыть заявку (сменить статус)")
        btn_close_order.pack(side="right", padx=5)

    return screen, btn_back, btn_arch, combo, search_inp, btn_find, btn_reset, tree, btn_report, btn_close_order


# --- 6. База заявок (в работе) ---
(frame_db, btn_db_back, btn_db_archive, db_criteria, db_search,
 btn_db_find, btn_db_reset, tree_db, btn_db_report, btn_db_close) = build_table_screen("База заявок", True)

# --- 7. Архив базы заявок ---
(frame_archive, btn_arch_back, _, arch_criteria, arch_search,
 btn_arch_find, btn_arch_reset, tree_archive, btn_arch_report, _) = build_table_screen("Архив базы заявок", False)

# Стартовый экран при запуске
show_frame(frame_login)

if __name__ == "__main__":
    root.mainloop()