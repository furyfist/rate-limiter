import sqlite3

# Connect to database file (creates the file if it does not exist)
connection = sqlite3.connect('rate_limiter.db')

# Create a cursor object to execute SQL commands
cursor = connection.cursor()

# Close the connection when finished
connection.close()