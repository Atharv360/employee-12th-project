import pymysql
from tkinter import messagebox
def connect_database():         #establishing connection with data base
    global mycursor, conn
    try:
        conn = pymysql.connect(host='localhost', user='root', password='root')
        mycursor = conn.cursor()
    except Exception as e:
        print("DB connection failed:", repr(e))
        messagebox.showerror("Database Error", f"Could not connect to MySQL:\n{e}")
        raise   # stop here so the real error is visible instead of a NameError later
    
    mycursor.execute('CREATE DATABASE IF NOT EXISTS employee_data;')
    mycursor.execute('USE employee_data;')
    mycursor.execute('CREATE TABLE IF NOT EXISTS data(id VARCHAR(20), name VARCHAR(50), phone VARCHAR(15), role VARCHAR(20), gender VARCHAR(10), salary VARCHAR(20));')
    


def insert(id, name, phone, role, gender, salary):
    mycursor.execute('INSERT INTO data VALUES (%s, %s, %s, %s, %s, %s)', (id, name, phone, role, gender, salary))
    conn.commit()

def id_exists(id):
    mycursor.execute('SELECT COUNT(*) FROM data WHERE id = %s', (id,))
    result = mycursor.fetchone()
    return result[0]>0


def fetch_employees():
    mycursor.execute('SELECT * FROM data')
    result = mycursor.fetchall()
    return result

def update(id,new_name,new_phone,new_role,new_gender,new_salary):
    mycursor.execute('UPDATE data SET name=%s, phone=%s, role=%s, gender=%s, salary=%s WHERE id=%s', (new_name, new_phone, new_role, new_gender, new_salary, id))
    conn.commit()

def delete(id):
    mycursor.execute('DELETE FROM data WHERE id = %s', (id,))
    conn.commit()

def search(option, value):
    mycursor.execute(f"SELECT * FROM data WHERE {option}=%s", (value,))
    result = mycursor.fetchall()
    return result

def delete_all():
    mycursor.execute('TRUNCATE TABLE data')
    conn.commit()

connect_database()