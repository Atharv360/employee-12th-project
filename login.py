from customtkinter import *
from PIL import Image
from tkinter import messagebox

def login():
    if usernameEntry.get() == '' and passwordEntry.get() == '':
        messagebox.showerror('Error', 'All fields are required')
    elif usernameEntry.get() == 'atharv' and passwordEntry.get() == '1234':
        messagebox.showinfo('Success', 'Login is successful')
        root.destroy()
        import ems
    else:
        messagebox.showerror('Error', 'Invalid username or password')


root = CTk()
root.geometry("930x478")
root.resizable(0,0)
root.title('login page')
image = CTkImage((Image.open('cover.jpg')), size=(930,478))
imageLable = CTkLabel(root, image=image, text='')
imageLable.place(x=0, y=0)
headinglable = CTkLabel(root, text='Employee Management System', bg_color='black', text_color='white', font=('times new roman', 30, 'bold'))
headinglable.place(x=20, y=100)

usernameEntry = CTkEntry(root, placeholder_text='Enter username')
usernameEntry.place(x=20, y=200)

passwordEntry = CTkEntry(root, placeholder_text='Enter password', show='*')
passwordEntry.place(x=20, y=250)

loginbutton = CTkButton(root, text='Login', command=login)
loginbutton.place(x=20, y=300)
root.mainloop()

