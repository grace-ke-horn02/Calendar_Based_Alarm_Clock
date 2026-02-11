import sqlite3

conn = sqlite3.connect('alarm_lists.db')  # Creates a new database file if it doesn’t exist
cursor = conn.cursor()