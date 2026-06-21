import sqlite3

def get_db():
    connection = sqlite3.connect('rate_limiter.db')
    cursor = connection.cursor()
    yield cursor 
    connection.close()

def init_db():
    connection = sqlite3.connect('rate_limiter.db')
    cursor = connection.cursor()

    with open('app/data.sql', 'r') as file:
        sql_script = file.read()
    
    cursor.executescript(sql_script)
    connection.commit()
    connection.close()