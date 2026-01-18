import sys
import os
from tkinter import *

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def show_text(text):
    info_label.config(text=text)

def show_image(file_path):
    global current_img
    current_img = PhotoImage(file=resource_path(file_path))
    image_label.config(image=current_img)

def show_traffic_light(type):
    images = {
        "Пешеходный": ("images/peshehod.png", "Красный человечек - стой!\nЗеленый человечек - иди!"),
        "Транспортный": ("images/car.png", "Красный - стоп!\nЖелтый - приготовься!\nЗеленый - можно ехать!")
    }
    if type in images:
        show_image(images[type][0])
        show_text(images[type][1])

def show_crossing():
    show_image("images/perekrestok.jpg")
    show_text("Это перекресток.\nЗдесь пересекаются две дороги.\nБудь внимателен!")

def show_sign(type):
    images = {
        "Пешеходный переход": ("images/peshehodperehod.png", "Здесь можно переходить дорогу.\nБудь внимателен!"),
        "Дети": ("images/deti.png", "Рядом детское учреждение.\nВодители, будьте осторожны!"),
        "Стоп": ("images/stop.png", "Обязательная остановка!\nПропусти всех, потом едь."),
        "Главная дорога": ("images/doroga.png", "Ты на главной дороге.\nТебя пропускают.")
    }
    if type in images:
        show_image(images[type][0])
        show_text(images[type][1])

root = Tk()
root.title("Перекресток")
root.geometry("900x700")

mainmenu = Menu(root)
root.config(menu=mainmenu)

filemenu = Menu(mainmenu, tearoff=0)
filemenu.add_command(label="Новая игра")
filemenu.add_separator()
filemenu.add_command(label="Выход", command=root.quit)
mainmenu.add_cascade(label="Файл", menu=filemenu)

traffic_menu = Menu(mainmenu, tearoff=0)
traffic_menu.add_command(label="Пешеходный", command=lambda: show_traffic_light("Пешеходный"))
traffic_menu.add_command(label="Транспортный", command=lambda: show_traffic_light("Транспортный"))
mainmenu.add_cascade(label="Светофоры", menu=traffic_menu)

crossing_menu = Menu(mainmenu, tearoff=0)
crossing_menu.add_command(label="Перекресток", command=show_crossing)
mainmenu.add_cascade(label="Перекрестки", menu=crossing_menu)

signs_menu = Menu(mainmenu, tearoff=0)
signs_menu.add_command(label="Пешеходный переход", command=lambda: show_sign("Пешеходный переход"))
signs_menu.add_command(label="Дети", command=lambda: show_sign("Дети"))
signs_menu.add_command(label="Стоп", command=lambda: show_sign("Стоп"))
signs_menu.add_command(label="Главная дорога", command=lambda: show_sign("Главная дорога"))
mainmenu.add_cascade(label="Знаки", menu=signs_menu)

helpmenu = Menu(mainmenu, tearoff=0)
helpmenu.add_command(label="Правила", command=lambda: show_text("1. Переходи на зеленый свет!\n2. Посмотри налево, потом направо!\n3. Иди по пешеходному переходу!\n4. Не играй на дороге!"))
mainmenu.add_cascade(label="Помощь", menu=helpmenu)

image_label = Label(root)
image_label.pack(pady=20)

info_label = Label(root, text="Выберите пункт меню или нажмите кнопку", font=("Arial", 14), wraplength=800, height=5, bg="lightblue")
info_label.pack(pady=10, padx=20, fill=X)

button_frame = Frame(root)
button_frame.pack(side=BOTTOM, fill=X, pady=10)

buttons_data = [
    ("Светофоры", lambda: show_traffic_light("Пешеходный")),
    ("Перекрестки", show_crossing),
    ("Знаки", lambda: show_sign("Пешеходный переход")),
    ("Правила", lambda: show_text("1. Красный - стой!\n2. Зеленый - иди!\n3. Смотри по сторонам!"))
]

for i, (text, command) in enumerate(buttons_data):
    btn = Button(button_frame, text=text, command=command, font=("Arial", 14), height=2, width=15)
    btn.grid(row=0, column=i, padx=20)

root.mainloop()