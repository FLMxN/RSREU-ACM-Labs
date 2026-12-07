# Лабораторная работа 19
# Создание GUI приложений: библиотека tkinter
# Программист: Машталеров Я.О., группа 643
# Принял: асс. Соколов Е.А., доц. Дмитриева Т.А.
# Дата: 07.12.2026
# Вариант 6. Вычисление периметра (длины окружности) фигуры
# Переменные:
#   storage_path - путь к файлу с историей вычислений
#   rb_var - номер выбранной фигуры (0 - четырёхугольник, 1 - треугольник,
#            2 - окружность)
#   fields - словарь "ключ поля": (подпись, поле ввода)
#   figures - описание фигур: название, поля ввода, подпись результата
#   label_text, label_root - подписи с формулой и результатом
#   text - многострочное текстовое поле для истории вычислений
#   popupmenu - контекстное меню текстового поля

import os
import tempfile
import tkinter as tk
import tkinter.ttk as ttk
from math import pi
from tkinter import messagebox as mb

try:
    from PIL import Image, ImageTk  # модуль для показа фотографии автора
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

# Путь к файлу с историей вычислений
storage_path = os.path.join(tempfile.gettempdir(), 'historyComputing.txt')

# Описание фигур: какие поля нужны и как подписать результат
figures = {
    0: {'name': 'четырёхугольник',
        'fields': ('a', 'b', 'c', 'd'),
        'caption': 'Периметр четырёхугольника'},
    1: {'name': 'треугольник',
        'fields': ('a', 'b', 'c'),
        'caption': 'Периметр треугольника'},
    2: {'name': 'окружность',
        'fields': ('r',),
        'caption': 'Длина окружности'},
}


def close_window():
    """Выход из приложения"""
    if mb.askyesno("Выход", "Вы действительно хотите выйти из приложения?"):
        root.destroy()


def program_description():
    """Отображение окна О программе"""
    mb.showinfo(
        "О программе",
        "Программа вычисления периметра (длины окружности) фигуры.\
Подготовлена в рамках выполнения лабораторной работы по дисциплине\
'Программирование'.")


def load_author_photo():
    """Загружает фотографию автора author.jpg (author.png) рядом со скриптом"""
    if not PIL_AVAILABLE:
        return None
    folder = os.path.dirname(os.path.abspath(__file__))
    for name in ('author.jpg', 'author.png'):
        path = os.path.join(folder, name)
        if os.path.exists(path):
            try:
                image = Image.open(path)
                image.thumbnail((260, 300))  # уменьшаем с сохранением пропорций
                return ImageTk.PhotoImage(image)
            except OSError:
                return None
    return None


def about_show():
    """Окно с информацией об авторе"""
    about = tk.Toplevel(root)
    about.title("Информация об авторе")
    about.resizable(False, False)

    photo = load_author_photo()
    if photo is not None:
        label_image = tk.Label(about, image=photo)
        label_image.image = photo  # сохраняем ссылку на изображение
        label_image.pack()
    else:
        # Если фотографии нет - рисуем условный портрет на холсте
        canvas = tk.Canvas(about, width=240, height=240,
                           bg='#e8e8e8', highlightthickness=0)
        canvas.create_oval(85, 45, 155, 115, fill='#333333')    # голова
        canvas.create_oval(55, 125, 185, 250, fill='#333333')   # плечи
        canvas.pack()

    tk.Label(about, text='Машталеров Я.О., группа 643').pack(pady=6)

    # Делаем дочернее окно модальным
    about.grab_set()        # перехват событий, происходящих в приложении
    about.focus_set()       # захват и удержание фокуса
    about.wait_window()


def read_file_history():
    """Отображение истории вычислений в текстовом поле"""
    if not os.path.exists(storage_path):
        mb.showinfo(title="Информация", message="Нет истории вычислений.")
    else:
        try:
            text.delete(1.0, tk.END)
            with open(storage_path, 'r', encoding='utf-8') as f:
                text.insert(1.0, f.read())
            text.focus_set()
        except OSError:
            mb.showerror('Ошибка!', 'Не удалось прочитать файл с историей!')


def save_file_history():
    """Запись результата в файл с историей вычислений"""
    try:
        if not os.path.exists(storage_path):
            f = open(storage_path, "w", encoding='utf-8')
            f.close()
        with open(storage_path, 'a', encoding='utf-8') as f:
            letter = label_text['text'] + '\n    ' + label_root['text'] + '\n'
            f.writelines(letter)
    except OSError:
        mb.showerror('Ошибка!', 'Не удалось записать файл с историей!')


def radiobutton_change():
    """Выбор переключателя делает видимыми или скрывает поля ввода,
    соответствующие выбранной фигуре"""
    for key, (label, entry) in fields.items():
        label.grid_remove()
        entry.grid_remove()
    for key in figures[rb_var.get()]['fields']:
        label, entry = fields[key]
        label.grid()
        entry.grid()
    data_clear()


def popup(event):
    """Определение выбора пункта контекстного меню"""
    popupmenu.post(event.x_root, event.y_root)


def history_clear():
    """Очистка многострочного текстового поля"""
    answer = mb.askyesno(title="Подтверждение действия",
                         message="Очистить историю?")
    if answer == True:
        text.delete(1.0, tk.END)


def data_clear():
    """Очистка полей ввода и подписей с результатами"""
    for label, entry in fields.values():
        entry.delete(0, tk.END)
    label_text['text'] = ''
    label_root['text'] = ''
    button_save['state'] = 'disable'
    button_clear['state'] = 'disable'


def run_solution():
    """Считывание размеров фигуры и вычисление результата"""
    figure = figures[rb_var.get()]
    try:
        values = [float(fields[key][1].get()) for key in figure['fields']]
    except ValueError:
        mb.showerror('Ошибка!', 'Проверьте значения размеров фигуры!')
    except Exception:
        mb.showerror('Ошибка!', 'Непонятная ошибка.')
    else:
        if any(value <= 0 for value in values):
            mb.showerror('Ошибка!', 'Размеры фигуры должны быть положительными!')
            return
        figure_solution(values)
        label_text['text'] = "Фигура: {}.".format(
            describe_figure(figure['name'], values))
        button_save['state'] = 'active'
        button_clear['state'] = 'active'


def describe_figure(name, values):
    """Текстовая запись выбранной фигуры для истории вычислений"""
    if name == 'окружность':
        return 'окружность, радиус = {:g}'.format(values[0])
    return '{} со сторонами {}'.format(
        name, ', '.join('{:g}'.format(value) for value in values))


def figure_solution(values):
    """Вычисление периметра (длины окружности)"""
    if rb_var.get() == 2:
        result = 2 * pi * values[0]
    else:
        result = sum(values)
    label_root['text'] = '{0} = {1:6.2f}.'.format(
        figures[rb_var.get()]['caption'], result)


# Настройка окна
root = tk.Tk()
root.title("Периметр фигуры")
root.geometry('500x400')
root.resizable(False, False)

# Настройка главного меню
mainmenu = tk.Menu(root)
root.config(menu=mainmenu)

# Создание выпадающего списка Файл
filemenu = tk.Menu(mainmenu, tearoff=0)
filemenu.add_command(label="Открыть...", command=read_file_history)
filemenu.add_separator()
filemenu.add_command(label="Выход", command=close_window)

helpmenu = tk.Menu(mainmenu, tearoff=0)
helpmenu.add_command(label="О программе", command=program_description)
helpmenu.add_command(label="Об авторе", command=about_show)

# Добавление выпадающих списков в главное меню
mainmenu.add_cascade(label="Файл", menu=filemenu)
mainmenu.add_cascade(label="Справка", menu=helpmenu)

# Создание вкладок
nb = ttk.Notebook(root)
nb.pack(fill='both', expand='yes')

frame1 = tk.Frame(root)
frame2 = tk.Frame(root)

nb.add(frame1, text='Вычисление периметра')
nb.add(frame2, text='История вычислений')

# Размещение элементов на вкладке "Вычисление периметра"
frame_koef = tk.LabelFrame(frame1, text="Размеры фигуры:")
frame_koef.grid(row=0, column=0, columnspan=2, padx=15, pady=5)

frame_type = tk.LabelFrame(frame1, text="Вид фигуры")
frame_type.grid(row=0, column=2, padx=5, pady=5, sticky='n')

frame_result = tk.Frame(frame1)
frame_result.grid(row=1, column=0, columnspan=2, padx=5, pady=5, sticky='n')

frame_button = tk.Frame(frame1)
frame_button.grid(row=1, column=2, padx=5, pady=5, sticky='n')

# Поля ввода для сторон четырёхугольника и радиуса окружности
fields = {}
row = 0
for key, caption in (('a', 'Сторона 1 = '), ('b', 'Сторона 2 = '),
                     ('c', 'Сторона 3 = '), ('d', 'Сторона 4 = '),
                     ('r', 'Радиус = ')):
    label = tk.Label(frame_koef, text=caption,
                     font=("Segoe UI", 11, "bold"), fg='#c21d4a')
    label.grid(row=row, column=0, padx=5, pady=5, sticky='w')
    entry = tk.Entry(frame_koef, width=10)
    entry.grid(row=row, column=1, padx=5, pady=5)
    fields[key] = (label, entry)
    row += 1

rb_var = tk.IntVar()
rb_var.set(0)
rb_quad = tk.Radiobutton(frame_type, variable=rb_var, text='четырёхугольник',
                         value=0, command=radiobutton_change)
rb_quad.grid(row=0, column=0, padx=5, pady=5, sticky='w')

rb_tri = tk.Radiobutton(frame_type, variable=rb_var, text='треугольник',
                        value=1, command=radiobutton_change)
rb_tri.grid(row=1, column=0, padx=5, pady=5, sticky='w')

rb_circle = tk.Radiobutton(frame_type, variable=rb_var, text='окружность',
                           value=2, command=radiobutton_change)
rb_circle.grid(row=2, column=0, padx=5, pady=5, sticky='w')

label_text = tk.Label(frame_result)
label_text.grid(row=0, column=0, sticky='w')

label_root = tk.Label(frame_result)
label_root.grid(row=1, column=0, sticky='w')

button_res = tk.Button(frame_button, width=12, text="Вычислить",
                       command=run_solution)
button_res.grid(row=0, column=0, padx=5, pady=2)

button_clear = tk.Button(frame_button, state='disabled', width=12,
                         text="Очистить", command=data_clear)
button_clear.grid(row=1, column=0, padx=5, pady=2)

button_save = tk.Button(frame_button, state='disabled', width=12,
                        text="Сохранить", command=save_file_history)
button_save.grid(row=2, column=0, padx=5, pady=2)

# Размещение элементов на вкладке "История вычислений"
# Многострочное поле с полосой прокрутки
text = tk.Text(frame2, wrap=tk.WORD)
scroll = tk.Scrollbar(frame2, command=text.yview)
scroll.pack(side=tk.RIGHT, fill=tk.Y)
text.config(yscrollcommand=scroll.set)
text.pack(side=tk.LEFT, fill='both', expand=True)

# Контекстное меню
popupmenu = tk.Menu(tearoff=0)
popupmenu.add_command(label="Очистить", command=history_clear)
popupmenu.add_command(label="Показать историю", command=read_file_history)
text.bind('<Button-3>', popup)

# Показываем поля, соответствующие выбранной по умолчанию фигуре
radiobutton_change()

root.mainloop()
