from tkinter import *
import tkinter.ttk as ttk
import tkinter as tk
from tkinter.messagebox import showerror, showinfo
from PIL import Image,ImageTk
import time
import tkinter.filedialog as filedialog
import os
from tkinter import messagebox
import json

root = Tk()
root.title("Pochitogochi")
root.geometry("1000x600")
root.iconbitmap('иконка.ico')

def Exit():
    root.destroy()

style = ttk.Style()
style.configure("краска_exit.TButton",padding=8,background="cyan")

выход = ttk.Button(root,text="Выход",style="краска_exit.TButton",command=Exit)
выход.place(x=475,y=540)

day = 1
son = 80
пища = 50
voda = 50
мани = 15
кров = 15
силы = 30

#удалить сохр
def udal(file_path):
    try:
        os.remove(file_path)
        messagebox.showinfo("Hell eee", f" '{file_path}' успешно удалён.")
    except Exception as e:
        messagebox.showerror("Error", f"Не удалось удалить сохранение '{file_path}': {e}")

# выбор сохр
def vibor_fuila():
    file_path = filedialog.askopenfilename()
    if file_path:
        udal(file_path)

# загрузка сохр
def zgr():
    global voda,пища,son,мани,day,кров,силы
    try:
        with open('save.json', 'r') as f:
            data = json.load(f)
            voda = data['Вода']
            пища = data['Еда']
            son = data['Сон']
            мани = data['Деньги']
            day = data['День']
            кров = data['Кровь']
            силы = data['Силы']
            update_display()
        print("Игра загружена")
        print(son)
    except FileNotFoundError:
        print("Файл сохранения не найден")

def save():
    data = {'Вода': voda, 'Еда': пища, 'Сон': son, 'Деньги': мани, 'День': day, 'Кровь': кров, 'Силы': силы}
    with open('save.json', 'w') as f:
        json.dump(data, f)
    print("Игра сохранена")

def update_display():
    var.set("Сон: "f"{son}")
    var1.set("Еда: "f"{пища}")
    var2.set("Вода: "f"{voda}")
    var4.set("Силы: "f"{силы}")
    var6.set("День: "f"{day}")
    var3.set("Деньги: "f"{мани} ¥")
    var5.set("Кровь: "f"{кров}")


menu=Menu(root)
nomenu=Menu(menu)
nomenu.add_command(label='Загрузить сохранение',command=zgr)
nomenu.add_command(label='Сохранить', command=save)
nomenu.add_command(label='Удалить сохранение',command=vibor_fuila)
menu.add_cascade(label='Меню', menu=nomenu)
root.config(menu=menu)


def да():
    showinfo(title="Инструкция", message="У тебя есть несколько показателей: еда,вода,сон,кровь,деньги и силы(энергия). "
                                         "Кнопки отвечают за повышения показателей. Еда и вода повышают силу на 2 ед.,сон повышает на 20 единиц,но тратит 20 ед. воды и еды. "
                                         "Охота даёт деньги и восполняет шкалу крови, но тратит силы,воду,еду и сон.Еда и вода стоят денег. "
                                         "Кстати чем больше крови, тем больше сил после сна восстановиться")

info_button = ttk.Button(root,text="Инструкция", command=да)
info_button.pack(anchor="ne", expand=1)

def сон():
    global son,voda,пища,силы,day
    son += 20
    print("сон",son)
    voda -= 20
    print("вода",voda)
    пища -= 20
    print("еда",пища)
    day += 1
    print("день",day)
    силы +=10
    print("повер",силы)

    if son >= 100:
        son = 100

    if пища <= 0:
        пища = 0

    if voda <= 0:
        voda = 0

    var.set("Сон: "f"{son}")
    var1.set("Еда: "f"{пища}")
    var2.set("Вода: "f"{voda}")
    var4.set("Силы: "f"{силы}")
    var6.set("День: "f"{day}")

    img = Image.open("Почита спит.jpg")
    img = img.resize((img.width // 3, img.height // 3))
    фото = ImageTk.PhotoImage(img)

    label2 = ttk.Label(root, image=фото)
    label2.place(x=300, y=80)

    прогрес['value'] = 0
    max_val = 100
    for i in range(max_val + 1):
        time.sleep(0.05)
        прогрес['value'] = i
        root.update()

        вода.config(state=tk.DISABLED)
        еда.config(state=tk.DISABLED)
        сон.config(state=tk.DISABLED)
        hunt.config(state=tk.DISABLED)

        label1.place_forget()

    прогрес.stop()
    print("Процесс завершен")

    label1.place(x=350, y=80)

    вода.config(state=tk.NORMAL)
    еда.config(state=tk.NORMAL)
    сон.config(state=tk.NORMAL)
    hunt.config(state=tk.NORMAL)

    if пища < 30 or voda < 30 or son >= 100:
        сон.config(state=tk.DISABLED)
    else:
        сон.config(state=tk.NORMAL)

style = ttk.Style()
style.configure("краска_сон.TButton",padding=8,background="Yellow")

сон = ttk.Button(root, text="Coн",style="краска_сон.TButton",command=сон)
сон.place(x=750, y=140)

img = Image.open("Обычный Почито.png")
img = img.resize((img.width//2, img.height//2))
фото = ImageTk.PhotoImage(img)

label1 = ttk.Label(root, image=фото)
label1.place(x=350, y=80)

def еда():
    global мани,пища,силы
    пища += 30
    мани -= 15
    print("бабло",мани)
    силы += 2


    if пища >= 100:
        пища = 100
    print("еда", пища)

    if кров >= 60:
        силы += 1

    if кров >= 120:
        силы += 2

    if кров >= 240:
        силы += 3

    if кров >= 480:
        силы += 4
    print("повер", силы)

    var1.set("Еда: "f"{пища}")
    var3.set("Деньги: "f"{мани} ¥")
    var4.set("Силы: "f"{силы}")

    img = Image.open("Почита ест.gif")
    img = img.resize((img.width // 2, img.height // 1))
    фото = ImageTk.PhotoImage(img)

    label2 = ttk.Label(root, image=фото)
    label2.place(x=330, y=80)

    прогрес['value'] = 0
    max_val = 100
    for i in range(max_val + 1):
        time.sleep(0.05)
        прогрес['value'] = i
        root.update()

        вода.config(state=tk.DISABLED)
        еда.config(state=tk.DISABLED)
        сон.config(state=tk.DISABLED)
        hunt.config(state=tk.DISABLED)

        label1.place_forget()

    прогрес.stop()
    print("Процесс завершен")

    label1.place(x=350, y=80)

    вода.config(state=tk.NORMAL)
    еда.config(state=tk.NORMAL)
    сон.config(state=tk.NORMAL)
    hunt.config(state=tk.NORMAL)

    if мани <= 15 or пища >= 100:
        еда.config(state=tk.DISABLED)
    else:
        еда.config(state=tk.NORMAL)

style = ttk.Style()
style.configure("краска_еда.TButton",padding=8,foreground="green",background="green")

еда = ttk.Button(root, text="Покормить",style="краска_еда.TButton",command=еда)
еда.place(x=750, y=90)


def вода():
    global мани,voda,силы
    voda += 30
    мани -= 10
    print("бабло",мани)
    силы += 2


    if кров >= 60:
        силы += 1

    if кров >= 120:
        силы += 2

    if кров >= 240:
        силы += 3

    if кров >= 480:
        силы += 4
    print("повер", силы)
    if voda >= 100:
        voda = 100
    print("вода", voda)

    var3.set("Деньги: "f"{мани} ¥")
    var2.set("Вода: "f"{voda}")
    var4.set("Силы: "f"{силы}")

    img = Image.open("Почита ест.gif")
    img = img.resize((img.width // 2, img.height // 1))
    фото = ImageTk.PhotoImage(img)

    label2 = ttk.Label(root, image=фото)
    label2.place(x=330, y=80)

    прогрес['value'] = 0
    max_val = 100
    for i in range(max_val + 1):
        time.sleep(0.05)
        прогрес['value'] = i
        root.update()

        вода.config(state=tk.DISABLED)
        еда.config(state=tk.DISABLED)
        сон.config(state=tk.DISABLED)
        hunt.config(state=tk.DISABLED)

        label1.place_forget()

    прогрес.stop()
    print("Процесс завершен")
    label1.place(x=350, y=80)
    вода.config(state=tk.NORMAL)
    еда.config(state=tk.NORMAL)
    сон.config(state=tk.NORMAL)
    hunt.config(state=tk.NORMAL)

    if мани <= 10 or voda >= 100:
        вода.config(state=tk.DISABLED)
    else:
        вода.config(state=tk.NORMAL)

прогрес=ttk.Progressbar(orient="horizontal", length=300)
прогрес.place(x=350, y=50)

style = ttk.Style()
style.configure("краска_вода.TButton",padding=8,foreground="blue", background="blue")

вода = ttk.Button(root, text="Напоить",style="краска_вода.TButton", command=вода)
вода.place(x=850, y=90)

def охота():
    global мани,son,voda,пища,кров,силы
    son -= 50
    print("сон",son)
    voda -= 30
    print("вода",voda)
    пища -= 30
    print("еда",пища)
    кров += 15
    print("кров",кров)
    силы -= 15
    print("повер",силы)
    мани += 60
    print("бабло",мани)

    if силы <= 0:
        силы = 0

    if son <= 0:
        son = 0

    if пища <= 0:
        пища = 0

    if voda <= 0:
        voda = 0

    var.set("Сон: "f"{son}")
    var1.set("Еда: "f"{пища}")
    var2.set("Вода: "f"{voda}")
    var3.set("Деньги: "f"{мани} ¥")
    var4.set("Силы: "f"{силы}")
    var5.set("Кровь: "f"{кров}")

    img = Image.open("Почито охота.jpg")
    img = img.resize((img.width // 2, img.height // 2))
    фото = ImageTk.PhotoImage(img)

    label2 = ttk.Label(root, image=фото)
    label2.place(x=330, y=80)

    прогрес['value'] = 0
    max_val = 100
    for i in range(max_val + 1):
        time.sleep(0.05)
        прогрес['value'] = i
        root.update()

        вода.config(state=tk.DISABLED)
        еда.config(state=tk.DISABLED)
        сон.config(state=tk.DISABLED)
        hunt.config(state=tk.DISABLED)

        label1.place_forget()

    прогрес.stop()
    print("Процесс завершен")

    label1.place(x=350, y=80)

    вода.config(state=tk.NORMAL)
    еда.config(state=tk.NORMAL)
    сон.config(state=tk.NORMAL)
    hunt.config(state=tk.NORMAL)
    if пища < 30 or voda < 30 or силы < 15 or son < 50:
        hunt.config(state=tk.DISABLED)
    else:
        hunt.config(state=tk.NORMAL)
    if пища < 30 or voda < 30:
        сон.config(state=tk.DISABLED)
    else:
        сон.config(state=tk.NORMAL)

style = ttk.Style()
style.configure("краска_охот.TButton",padding=8,foreground="red",background="red")

hunt = ttk.Button(root, text="Охотиться на демонов",style="краска_охот.TButton", command=охота)
hunt.place(x=850, y=140)


var = tk.StringVar()
var.set("Сон: "f"{son}")

label_son=Label(root,textvariable=var)
label_son.place(x=20, y=30)

var1 = tk.StringVar()
var1.set("Еда: "f"{пища}")

label_eda=Label(root,textvariable=var1)
label_eda.place(x=20, y=50)

var2 = tk.StringVar()
var2.set("Вода: "f"{voda}")

label_voda=Label(root,textvariable=var2)
label_voda.place(x=20, y=70)

var3 = tk.StringVar()
var3.set("Деньги: "f"{мани} ¥")

label_many=Label(root,textvariable=var3)
label_many.place(x=20, y=90)

var4 = tk.StringVar()
var4.set("Силы: "f"{силы}")

label_silly=Label(root,textvariable=var4)
label_silly.place(x=20, y=110)

var5 = tk.StringVar()
var5.set("Кровь: "f"{кров}")

label_blood=Label(root,textvariable=var5)
label_blood.place(x=20, y=130)

var6 = tk.StringVar()
var6.set("День: "f"{day}")

label_day=Label(root,textvariable=var6)
label_day.place(x=20, y=200)

data = {
        "username": var1.get(),
        "theme": var.get()
    }


def check_any(*args):
    if мани <= 15 or пища >= 100:
        еда.config(state=tk.DISABLED)
    if мани <= 10 or voda >= 100:
        вода.config(state=tk.DISABLED)
    else:
        еда.config(state=tk.NORMAL)
        вода.config(state=tk.NORMAL)

def check_сон(*args):
    if пища < 30 or voda < 30 or son >= 100:
        сон.config(state=tk.DISABLED)
    else:
        сон.config(state=tk.NORMAL)

def check_охота(*args):
    if пища < 30 or voda < 30 or силы < 15 or son < 50:
        hunt.config(state=tk.DISABLED)
    else:
        hunt.config(state=tk.NORMAL)

def ERROR(*args):
    if пища <= 50 and voda <= 20 and мани <=5:
        showerror(title="Error!", message="ВЫ проиграли!!!!")

var1.trace_add("write", check_any)
var2.trace_add("write", check_any)

var1.trace_add("write", check_сон)
var2.trace_add("write", check_сон)

var.trace_add("write", check_охота)
var1.trace_add("write", check_охота)
var2.trace_add("write", check_охота)
var4.trace_add("write", check_охота)

var1.trace_add("write", ERROR)
var2.trace_add("write", ERROR)
var3.trace_add("write", ERROR)

root.mainloop()