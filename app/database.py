import sqlite3

def get_db():
    connection = sqlite3.connect('rate_limiter.db')
    cursor = connection.cursor()
    yield cursor 
    connection.close()







