from customtkinter import *
from PIL import Image
from tkinter import ttk, messagebox
import database

#--------------------functions---------------------

def delete_all_employees():
    result = messagebox.askyesno("Confirm", "Are you sure you want to delete all employees?")
    if result:
        database.delete_all()
    else:
        pass

def show_all_employee():
    treeview_data()
    searchEntry.delete(0, END)
    searchBox.set("Select Field")

def search_employee():
    if searchEntry.get() == '':
        messagebox.showerror("Error", "Please enter a search term")
        return
    elif searchBox.get() == 'Search By':
        messagebox.showerror("Error", "Please select a search field")
        return
    else:
       searched_data =  database.search(searchBox.get(),searchEntry.get())
       tree.delete(*tree.get_children())
       for employee in searched_data:
           tree.insert('',END, values=employee)

def delete_employee():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showerror("Error", "Please select an employee to delete")
        return
    else:
        database.delete(idEntry.get())
        treeview_data()
        clear
        messagebox.showinfo("Success", "Employee deleted successfully")

def update_employee():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showerror("Error", "Please select an employee to update")
        return
    else:
        database.update(idEntry.get(),nameEntry.get(),phoneEntry.get(),rolebox.get(),genderbox.get(),salaryEntry.get())
        treeview_data()
        clear()
        messagebox.showinfo("Success", "Employee updated successfully")

def selection(event):
    selected_item = tree.selection()
    if selected_item:
        row = tree.item(selected_item)['values']

        clear()  # optional, prevents duplicate text

        idEntry.insert(0, row[0])
        nameEntry.insert(0, row[1])
        phoneEntry.insert(0, row[2])
        rolebox.set(row[3])
        genderbox.set(row[4])
        salaryEntry.insert(0, row[5])

def clear(value=False):
    if value:
        tree.selection_remove(tree.focus())
    idEntry.delete(0, END)
    nameEntry.delete(0, END)
    phoneEntry.delete(0, END)
    rolebox.set("Select Role")
    genderbox.set("Select Gender")
    salaryEntry.delete(0, END)

def treeview_data():
    employees = database.fetch_employees()
    tree.delete(*tree.get_children())
    for employee in employees:
        tree.insert('',END, values=employee)

def add_employee():
    if idEntry.get() == "" or nameEntry.get() == "" or phoneEntry.get() == "" or salaryEntry.get() == "":
        messagebox.showerror("Error", "Please fill all the fields")
    elif database.id_exists(idEntry.get() ):
        messagebox.showerror("Error", "Employee ID already exists")
        
    else:
        database.insert(idEntry.get(),nameEntry.get(),phoneEntry.get(),rolebox.get(),genderbox.get(),salaryEntry.get())
        messagebox.showinfo("Success", "Employee added successfully")
        clear()



#----------------------GUI parts-----------------------------

# Main Window
window = CTk()
window.geometry("930x580")
window.title("Employee Management System")

# Configure grid
window.grid_columnconfigure(1, weight=1)
window.grid_rowconfigure(1, weight=1)

# Banner Image
logo = CTkImage(Image.open("bg.jpg"), size=(930, 158))
logo_label = CTkLabel(window, image=logo, text="")
logo_label.grid(row=0, column=0, columnspan=2)

# ================= LEFT FRAME =================

leftFrame = CTkFrame(window)
leftFrame.grid(row=1, column=0, padx=10, pady=10, sticky="ns")

idlable = CTkLabel(leftFrame, text="Employee ID",
                   font=("times new roman", 20, "bold"))
idlable.grid(row=0, column=0, padx=20, pady=15, sticky='w')

idEntry = CTkEntry(leftFrame)
idEntry.grid(row=0, column=1)

namelable = CTkLabel(leftFrame, text="Employee Name",
                     font=("times new roman", 20, "bold"))
namelable.grid(row=1, column=0, padx=20, pady=15, sticky='w')

nameEntry = CTkEntry(leftFrame)
nameEntry.grid(row=1, column=1)

phonelable = CTkLabel(leftFrame, text="Phone Number",
                      font=("times new roman", 20, "bold"))
phonelable.grid(row=2, column=0, padx=20, pady=15, sticky='w')

phoneEntry = CTkEntry(leftFrame)
phoneEntry.grid(row=2, column=1)

rolelable = CTkLabel(leftFrame, text="Role",
                     font=("times new roman", 20, "bold"))
rolelable.grid(row=3, column=0, padx=20, pady=15, sticky='w')

rolebox = CTkComboBox(
    leftFrame,
    values=["Manager", "Team Lead", "Developer", "Tester"]
)
rolebox.grid(row=3, column=1)
rolebox.set("Select Role")

genderlable = CTkLabel(leftFrame, text="Gender",
                       font=("times new roman", 20, "bold"))
genderlable.grid(row=4, column=0, padx=20, pady=15, sticky='w')

genderbox = CTkComboBox(
    leftFrame,
    values=["Male", "Female", "Other"]
)
genderbox.grid(row=4, column=1)
genderbox.set("Select Gender")

salarylable = CTkLabel(leftFrame, text="Salary",
                       font=("times new roman", 20, "bold"))
salarylable.grid(row=5, column=0, padx=20, pady=15, sticky='w')

salaryEntry = CTkEntry(leftFrame)
salaryEntry.grid(row=5, column=1)

# ================= RIGHT FRAME =================

rightFrame = CTkFrame(window)
rightFrame.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

# Configure columns
for i in range(4):
    rightFrame.grid_columnconfigure(i, weight=1)

search_options = ['id', 'name', 'phone', 'role', 'gender', 'salary']

searchBox = CTkComboBox(rightFrame,values=search_options,width=140)
searchBox.grid(row=0, column=0, padx=5, pady=10)
searchBox.set("Select Field")

searchEntry = CTkEntry(rightFrame,width=180)
searchEntry.grid(row=0, column=1, padx=5, pady=10)

searchButton = CTkButton(rightFrame,text="Search",width=100,command=search_employee)
searchButton.grid(row=0, column=2, padx=5, pady=10)

showButton = CTkButton(rightFrame,text="Show All",width=100,command=show_all_employee)
showButton.grid(row=0, column=3, padx=5, pady=10)

# ================= TREEVIEW =================

tree = ttk.Treeview(rightFrame, height=13)

tree['columns'] = ("id","name","phone","role","gender","salary")

tree['show'] = 'headings'

tree.heading("id", text="Employee ID")
tree.heading("name", text="Employee Name")
tree.heading("phone", text="Phone Number")
tree.heading("role", text="Role")
tree.heading("gender", text="Gender")
tree.heading("salary", text="Salary")

tree.column("id", width=100, anchor=CENTER)
tree.column("name", width=150, anchor=CENTER)
tree.column("phone", width=120, anchor=CENTER)
tree.column("role", width=120, anchor=CENTER)
tree.column("gender", width=100, anchor=CENTER)
tree.column("salary", width=100, anchor=CENTER)

tree.grid(row=1,column=0,columnspan=4,padx=10,pady=10,sticky="nsew")

# Scrollbar
scrollbar = ttk.Scrollbar(rightFrame,orient="vertical",command=tree.yview)

tree.configure(yscrollcommand=scrollbar.set)

scrollbar.grid(row=1,column=4,sticky='ns')

buttonFrame = CTkFrame(window)
buttonFrame.grid(row=2,column=0,columnspan=2,padx=10,pady=10,sticky="ew")

newButton = CTkButton(buttonFrame, text='New Employee',command=lambda: clear(True))
newButton.grid(row=0, column=0, padx=10, pady=10)

addButton = CTkButton(buttonFrame, text='Add Employee',command=add_employee)
addButton.grid(row=0, column=1, padx=10, pady=10)

updateButton = CTkButton(buttonFrame, text='Update Employee',command=update_employee)
updateButton.grid(row=0, column=2, padx=10, pady=10)

deleteButton = CTkButton(buttonFrame, text='Delete Employee',command = delete_employee)
deleteButton.grid(row=0, column=3, padx=10, pady=10)

deleteallButton = CTkButton(buttonFrame, text='Delete All Employees',command=delete_all_employees)
deleteallButton.grid(row=0, column=4, padx=10, pady=10)

treeview_data()

tree.bind('<ButtonRelease-1>', selection)

window.mainloop()
