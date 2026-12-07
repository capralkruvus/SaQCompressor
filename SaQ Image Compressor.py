import os
from tkinter import (
    Tk, Frame, Label, Button, Menu,
    StringVar, NW, SW, SOLID, END, Y
)
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import filedialog, PhotoImage
import sys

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


frame = Frame(borderwidth=1, relief=SOLID, padx=8, pady=10, bg='#171c26')
frame_screen = Frame(borderwidth=1, relief=SOLID, padx=8, pady=10, bg='#171c26')
frame_right = Frame(borderwidth=1, relief=SOLID, padx=8, pady=10, bg='#171c26')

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
	if lvl == 'Strong':
		answer = (round(int(width)/100*25)), (round(int(height)/100*25))
		return answer
	elif lvl == 'Medium':
		answer = (round(int(width)/100*50)), (round(int(height)/100*50))
		return answer
	elif lvl == 'Light':
		answer = (round(int(width)/100*75)), (round(int(height)/100*75))
		return answer
	else:
		answer = None
		return answer


def formula_qua():
	if qua == 'High':
		answer = 90
		return answer
	elif qua == 'Normal':
		answer = 75
		return answer
	elif qua == 'Low':
		answer = 50
		return answer
	else:
		answer = 100
		return answer





def start_func():
	try:
		os.makedirs('Compressed Files', exist_ok=True)

		status['text'] = 'Status - Initializing'
		if filepath in ('C:/', ''):
			status['text'] = 'Status - Change path!'
			return
		else:
			if lvl in ('Not Compress', 'Light', 'Medium', 'Strong'):
				if qua in ('Standard', 'High', 'Normal', 'Low'):
					progression['value'] = 20
					status['text'] = 'Status - Initializing Completed'
					if lvl == 'Not Compress':
						progress['text'] = 'Progress - 20 %'
						img = Image.open(filepath)
						qua_new = formula_qua()
						new_filename = f'Compressed Files\\compressed_{file}'
						try:
							img.save(new_filename, quality=qua_new, optimize=True)
							status['text'] = 'Status - Succefully!!!'
							progression['value'] = 100
							progress['text'] = 'Progress - 100 %'

						except OSError:
							img = img.convert("RGB")
							img.save(new_filename, quality=qua_new, optimize=True)
							progression['value'] = 100
							progress['text'] = 'Progress - 100 %'
					else:
						img = Image.open(filepath)
						height = img.height
						width = img.width
						new_img_size = formula_lvl(width, height)
					
						img = img.resize(new_img_size)
						qua_new=formula_qua()
						new_filename = f'Compressed Files\\compressed_{file}'
						try:
							img.save(new_filename, quality=qua_new, optimize=True)
							status['text'] = 'Status - Succefully!!!'
							progression['value'] = 100
							progression.stop()
							progress['text'] = 'Progress - 100 %'
						except OSError:
							img = img.convert("RGB")
							img.save(new_filename, quality=qua_new, optimize=True)
							status['text'] = 'Status - Succefully!!!'
							progression['value'] = 100
							progress['text'] = 'Progress - 100 %'
					


				else:
					status['text'] = 'Status - QUALITY ERROR'
			else:
				status['text'] = 'Status - LVL ERROR'
	except Exception as e:
		status['text'] = f'Status - ERROR: {e}'
		print(f"ERROR: {e}")










def testing(ext):
    passed_ext = ['png', 'jpeg', 'jpg', 'ppm', 'gif', 'tiff', 'bmp']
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

def selected_level(event):
	global lvl
	lvl = level_c.get()


def selected_quality(event):
	global qua
	qua = quality_c.get()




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





change_lvl_txt = Label(frame, text="Change the compression ratio:", font=("Comic Sans MS", 10), bg='#171c26', fg='white')
change_lvl_txt.pack(anchor=NW)


levels_bar = ["Strong", "Medium", "Light", "Not Compress"]
levels_var = StringVar(value=levels_bar[3])

level_c = ttk.Combobox(frame,textvariable=levels_var, values=levels_bar, font=("Comic Sans MS", 10), state='readonly')
level_c.pack(anchor=NW, padx=6, pady=6)
level_c.bind("<<ComboboxSelected>>", selected_level)



change_text = Label(frame, text="Change level of Quality", font=("Comic Sans MS", 10), bg='#171c26', fg='white')
change_text.pack(anchor=NW)


quality_bar = ["High", "Normal", "Low", "Standard"]
quality_var = StringVar(value=quality_bar[3])

quality_c = ttk.Combobox(frame,textvariable=quality_var, values=quality_bar, font=("Comic Sans MS", 10), state='readonly')
quality_c.pack(anchor=NW, padx=6, pady=6)
quality_c.bind("<<ComboboxSelected>>", selected_quality)


btn = Button(frame, text="START", font=("Comic Sans MS", 20), command=lambda: start_func(), borderwidth=1, relief=SOLID, bg='black', fg='white')
btn.pack(anchor=SW, padx=10, pady=45)


frame.pack(anchor=NW, fill=Y, padx=5, pady=5)





frame_screen.place(relx=0.25, rely=0.01, height=350, width=450)
progress = Label(frame_right, text=f'Progress - 0 %', font=('Comic Sans MS', 10), fg='white', bg='#171c26')
progress.place(relx=0.00, rely=0.00)



status = Label(frame_right, text=f'Status - None', font=('Comic Sans MS', 10), fg='white', bg='#171c26')
status.place(relx=0.00, rely=0.05)

frame_right.place(relx=0.76, rely=0.01, height=390, width=210)


progression = ttk.Progressbar(orient="horizontal", length=400, value=0, maximum=101)
progression.place(relx=0.27, rely=0.92)












root.mainloop()


