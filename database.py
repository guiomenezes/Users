import mysql.connector
from datetime import datetime

def db_connection():
    connection = mysql.connector.connect(
        host = 'localhost',
        user = 'gmenezes',
        password = 'Arievilo524@',
        database = 'Users_db'
    )
    return connection


def create_user(first_name, last_name, email, id_number, date_of_birth):

    converted_date = datetime.strptime(date_of_birth, '%d/%m/%Y')
    mysql_date = converted_date.strftime('%Y-%m-%d')

    connection = db_connection()
    cursor = connection.cursor()
    cursor.execute('INSERT INTO users (first_name, last_name, email, id_number, date_of_birth) VALUES (%s, %s, %s, %s, %s)', (first_name, last_name, email, id_number, mysql_date))
    connection.commit()
    cursor.close()
    connection.close()

def edit_user(user_id,first_name, last_name, email, id_number, date_of_birth):
    converted_date = datetime.strptime(date_of_birth, '%d/%m/%Y')
    mysql_date = converted_date.strftime('%Y-%m-%d')

    connection = db_connection()
    cursor = connection.cursor()
    cursor.execute('UPDATE users SET first_name = %s, last_name = %s, email = %s, id_number = %s, date_of_birth = %s WHERE user_id = %s', (first_name, last_name, email, id_number, mysql_date, user_id))
    connection.commit()
    cursor.close()
    connection.close()

def delete_user(user_id):
    connection = db_connection()
    cursor = connection.cursor()
    cursor.execute('DELETE FROM users WHERE user_id = %s', (user_id,))
    connection.commit()
    cursor.close()
    connection.close()

def show_selected_user(user_id):
    connection = db_connection()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM users WHERE user_id = %s', (user_id,))
    user = cursor.fetchone()
    cursor.close()
    connection.close()
    return user
    

def show_user():
    connection = db_connection()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM users')
    users = cursor.fetchall()
    cursor.close()
    connection.close()
    return users


