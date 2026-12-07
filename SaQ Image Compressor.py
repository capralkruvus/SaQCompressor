import os
from tkinter import (
    Tk, Frame, Label, Button, Menu,
    StringVar, NW, SW, SOLID, END, Y, HORIZONTAL, DoubleVar
)
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import filedialog, PhotoImage
import sys, webbrowser

filepath = 'C:/'
lvl = 'Not Compress'
qua = 'High'
root = Tk()
root.title("Shape and Quality Image Compressor")
root.geometry("900x400")
root.resizable(False, False)
main_menu = Menu()
root.option_add("*tearOff", False)
root.config(bg = "#10141c", menu=main_menu)
lvl_of_main = DoubleVar(value=80)
lvl_qua = DoubleVar(value=80)


frame = Frame(borderwidth=1, relief=SOLID, padx=8, pady=10, bg='#171c26')
frame_screen = Frame(borderwidth=1, relief=SOLID, padx=8, pady=10, bg='#171c26')
frame_right = Frame(borderwidth=1, relief=SOLID, padx=8, pady=10, bg='#171c26')

style = ttk.Style()
style.theme_use('clam')

style.configure(
    'Custom.Horizontal.TScale',
    background='#171c26',
    troughcolor='#303846',
    bordercolor='#171c26'
)

icon_png_base64 = '''
iVBORw0KGgoAAAANSUhEUgAAACAAAAAgCAYAAABzenr0AAADgklEQVR4nM1XzSt8URh+75nrIzKGSBZIwihLqWEhxUIWFsQOYaOUsrK0sZIVFuYfmIxSVmpSSimklKykNEkaCzWZzGjm3vfX++ac3DEfd+5M+T11OnfO1/Pc9zznPXc0RET4Q4i/JP8vBOjFLkA7aJqmeiYIIUDTNC75oBXjASImsmxIpVIsQgoqqQDzmzwej8Pa2ho8Pz+D1+uF
vr4+Lh0dHRZSoskoAh3AMAyuT09Psb+/n17AUsrLy7G3txeXl5fx+PgYI5FI1rXACTmVl5cXbGpqwpqaGtR1nUtZWRm6XK5fghoaGvDx8dEi3rGAVCrF9fT0NC/e3t7OtaZpipCehRAsiqJBbX6/n+clk0nLeqKQfTcMA1wuF5yfn0MwGASPxwOxWIz7qL2zs1PtN3mETCi9IselQ9gll14lEWQ6niwEJBIJ1e92u6Gnpwd0XbccQxLh8/n4+ZcR
0SZk6Pb29jikFOK6ujoOMYWc9n5ycpJ94fV6eYz0w8zMTMb9t+0BOTEcDqPH4+GFSYDb7eZa7v/9/T0eHBxgdXU1TkxMcNvw8DB+fHzwGqZpFi7ANE02HkVgcHCQFyW3U11fX8/kVLq6ujAej/Oc29tb/Pr6wouLC0wkEmqdTIB85DL0c3NzTFpRUcH1ysoKjo2NKedvbW3xOCLOtE42QC4Bknx9fd1yrldXV7m9u7ubf5MX3t7eFJkMN0UuF3lO
AZJ8c3NTEbe0tODh4SG3UyIiD1D77OysJUcUAshFvr29rRw/NDSEr6+v3E5veH19rcx3cnKi3rhoAclv8kAgwItXVVVxRgsGg9wei8WYbH9/n/vb2tryGi0XxM+cQJmLksjNzQ3Mz89z2+fnJ7eHw2FONjLJhEIh7o9Go/D09GRJVgUB0876+/s7Hy/qGhgYwMXFRVxYWMCHhwd+QyrRaBQbGxuVN6ampniu4y0wvm84Or90jfp8Pjw7O/s1WBKE
QiHLkRwdHbW8hCMBhMvLSzw6OsL0PEDlZ07Y2NhQBhwZGWFzZst0+QDZOjKFUwpYWlpi8vHxcTXOCTnBYkK6tei2k9drOsh8JDoSifBNuLu7y+Pkt58TaBwG+4ZlotbWVmhuboarqyv1jeAUwu5Aig6R393dQW1tLezs7Ki2YqAVEgECfdlUVlZyPigFtEIF2P1PYBfCySTSXApyxwKK3feiBZQS/wAkwcw6v8LqXAAAAABJRU5ErkJggg==
'''


def base_64_to_image(base64img):
	import base64
	image_data = base64.b64decode(base64img)
	photo_img = PhotoImage(data=image_data)
	return photo_img

icon = base_64_to_image(icon_png_base64)
root.iconphoto(True, icon)


def formula_lvl(width, height):
    scale = lvl_of_main.get() / 100

    new_width = round(width * scale)
    new_height = round(height * scale)

    return new_width, new_height



def format_size(size):
    if size < 1024:
        return f'{size} B'
    elif size < 1024 ** 2:
        return f'{size / 1024:.2f} KB'
    else:
        return f'{size / (1024 ** 2):.2f} MB'





def start_func():
    try:
        if filepath in ('C:/', ''):
            status['text'] = 'Status - Change path!'
            return

        os.makedirs('Compressed Files', exist_ok=True)

        status['text'] = 'Status - Initializing'
        progression['value'] = 20
        progress['text'] = 'Progress - 20 %'

        img = Image.open(filepath)
        original_width, original_height = img.size
        original_size = os.path.getsize(filepath)
        before_info.config(
            text=f'Before Compression:\nShape: {original_width} x {original_height}\nSize: {format_size(original_size)}'
        )
        img_format = img.format

        # Получаем степень сжатия
        new_img_size = formula_lvl(img.width, img.height)

        # Изменяем разрешение
        if lvl_of_main.get() < 100:
            img = img.resize(new_img_size, Image.LANCZOS)

        new_filename = f'Compressed Files\\compressed_{file}'

        # Сохранение изображения
        if img_format == 'JPEG':
            if img.mode != 'RGB':
                img = img.convert('RGB')
            img.save(new_filename, quality=int(lvl_qua.get()), optimize=True)
        elif img_format == 'WEBP':
            img.save(new_filename, quality=int(lvl_qua.get()), method=6)
        else:
            img.save(new_filename, optimize=True)
        new_size = os.path.getsize(new_filename)

        after_info.config(
            text=f'After Compression:\nShape: {img.width} x {img.height}\nSize: {format_size(new_size)}'
        )

        status['text'] = 'Status - Successfully!!!'
        progression['value'] = 100
        progress['text'] = 'Progress - 100 %'

    except Exception as e:
        status['text'] = f'ERROR: {e}'
        print(f'ERROR: {e}')








def testing(ext):
    passed_ext = ['png', 'jpeg', 'jpg', 'ppm', 'tiff', 'bmp', 'webp']
    if not ext:
        return 0
    return 1 if ext.lower() in passed_ext else 0



def path_to_upload_file():
    global filepath, file, ext
    path = filedialog.askopenfilename()
    if not path:
        return
    filepath = path
    progression['value'] = 0
    progress['text'] = 'Progress - 0 %'
    before_info.config(text='Before Compression:\nShape -\nSize -')
    after_info.config(text='After Compression:\nShape -\nSize -')

    file = filepath.split('/')[-1]
    ext = file.split('.')[-1]
    a = testing(ext)
    if a == 1:
        entry['state'] = 'normal'
        entry.delete(0, END)
        entry.insert(0, filepath)
        entry['state'] = 'disabled'
        show_preview(filepath)
    else:
        ext = None
        file = None
        filepath = 'C:/'
        entry['state'] = 'normal'
        entry.delete(0, END)
        entry.insert(0, 'C:/')
        entry['state'] = 'disabled'
        status['text'] = 'Status - Extension ERROR'


def show_preview(path):
    # очистить старую картинку из frame_screen
    for w in frame_screen.winfo_children():
        w.destroy()

    try:
        img = Image.open(path)
        # подгоняем под размер фрейма (450×350 с отступами)
        img.thumbnail((420, 320), Image.LANCZOS)
        photo = ImageTk.PhotoImage(img)

        lbl = Label(frame_screen, image=photo, bg='#171c26')
        lbl.image = photo   # ← ВАЖНО: держим ссылку, иначе Tkinter удалит картинку
        lbl.pack(expand=True)
    except Exception as e:
        Label(frame_screen, text=f"Не удалось открыть:\n{e}",
              bg='#171c26', fg='red', font=("Comic Sans MS", 10)).pack(expand=True)





def exit_func(): # Код Exit
	sys.exit()

"""
def dismiss(window):    #Код Settings
    window.grab_release() 
    window.destroy()
 
def click():    # Окно
    window = Toplevel()
    window.title("Новое окно")
    window.geometry("250x200")
    window.protocol("WM_DELETE_WINDOW", lambda: dismiss(window)) # перехватываем нажатие на крестик
    window.grab_set()       # захватываем пользовательский ввод
"""





 
file_menu = Menu()
file_menu.add_command(label="Open", command=path_to_upload_file)
file_menu.add_command(label="Save")
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_func)
main_menu.add_cascade(label="File", menu=file_menu)
#main_menu.add_cascade(label="Settings", command=click)
root.config(menu=main_menu)



change_text = Label(frame, text="Change path to file:", font=("Comic Sans MS", 11), bg='#171c26', fg='white')
change_text.pack(anchor=NW)


entry = ttk.Entry(frame, font=("Comic Sans MS", 10))
entry.pack(anchor=NW, padx=5, pady=5)
entry.insert(0, "C:/")
entry['state'] = 'disabled'






button = Button(frame, text='Browse', command=path_to_upload_file, bg='#171c26', borderwidth=1, fg='white', font=('Comic Sans MS', 10), relief=SOLID)
button.pack(anchor=NW, padx=8, pady=8)








slider_value = StringVar(value=f"Shape:{lvl_of_main.get():.1f}%")
def update_slider(value):
    slider_value.set(f"Shape:{float(value):.1f}%")

slider_qua_value = StringVar(value=f"Quality:{lvl_qua.get():.1f}%")
def update_slider_qua(value):
    slider_qua_value.set(f"Quality:{float(value):.1f}%")

change_lvl_txt = Label(frame, textvariable=slider_value, font=("Comic Sans MS", 10), bg='#171c26', fg='white')
change_lvl_txt.pack(anchor=NW)
#MY MAIN WORK ZONE
horizontalScale = ttk.Scale(frame, orient=HORIZONTAL, length=200, from_=1.0, to=100.0, variable=lvl_of_main, command=update_slider, style='Custom.Horizontal.TScale')
horizontalScale.pack(anchor=NW, padx=6, pady=6)

#change_text = Label(frame, textvariable=slider_value, font=("Comic Sans MS", 10), bg='#171c26', fg='white')
#change_text.pack(anchor=NW)

change_text = Label(frame, textvariable=slider_qua_value, font=("Comic Sans MS", 10), bg='#171c26', fg='white')
change_text.pack(anchor=NW)

horizontalScaleQua = ttk.Scale(frame, orient=HORIZONTAL, length=200, from_=60.0, to=100.0, variable=lvl_qua, command=update_slider_qua, style='Custom.Horizontal.TScale')
horizontalScaleQua.pack(anchor=NW, padx=6, pady=6)










btn = Button(frame, text="START", font=("Comic Sans MS", 20), command=lambda: start_func(), borderwidth=1, relief=SOLID, bg='black', fg='white')
btn.pack(anchor=SW, padx=10, pady=45)


frame.pack(anchor=NW, fill=Y, padx=5, pady=5)





frame_screen.place(relx=0.27, rely=0.01, height=350, width=432)
progress = Label(frame_right, text=f'Progress - 0 %', font=('Comic Sans MS', 10), fg='white', bg='#171c26')
progress.place(relx=0.00, rely=0.00)



status = Label(frame_right, text=f'Status - None', font=('Comic Sans MS', 10), fg='white', bg='#171c26')
status.place(relx=0.00, rely=0.05)

info = Label(
    frame_right,
    text='INFO:\n'
     'Quality: JPEG/JPG/WebP.\n'
     'Higher quality = larger files.\n'
     'Higher than original may\n'
     'increase file size.',
    font=('Comic Sans MS', 9),
    fg='white',
    bg='#171c26',
    justify='left'
)
info.place(relx=0.0, rely=0.1, anchor='nw')



before_info = Label(
    frame_right,
    text='Before Compression:\nShape -\nSize -',
    font=('Comic Sans MS', 10),
    fg='white',
    bg='#171c26',
    justify='left',
    anchor='w'
)
before_info.place(x=0, y=135)

after_info = Label(
    frame_right,
    text='After Compression:\nShape -\nSize -',
    font=('Comic Sans MS', 10),
    fg='white',
    bg='#171c26',
    justify='left',
    anchor='w'
)
after_info.place(x=0, y=210)

link = Label(
    frame_right,
    text='GitHub',
    font=('Comic Sans MS', 10, 'underline'),
    fg='#4da6ff',
    bg='#171c26',
    cursor='hand2'
)
link.place(x=0, y=275)

link.bind('<Button-1>', lambda e: webbrowser.open('https://github.com/capralkruvus'))



youtube = Label(
    frame_right,
    text='YouTube',
    font=('Comic Sans MS', 10, 'underline'),
    fg='#ff4444',
    bg='#171c26',
    cursor='hand2'
)
youtube.place(x=0, y=300)

youtube.bind('<Button-1>', lambda e: webbrowser.open('https://www.youtube.com/@CAPRAL-KRUVUS'))

frame_right.place(relx=0.76, rely=0.01, height=390, width=210)


progression = ttk.Progressbar(orient="horizontal", length=380, value=0, maximum=101)
progression.place(relx=0.30, rely=0.92)












root.mainloop()


