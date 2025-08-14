import sqlite3

conn = sqlite3.connect('maintenance.db')
cursor = conn.cursor()

# Add departments
departments = [("Electrical",), ("Mechanical",), ("IT",)]
cursor.executemany("INSERT INTO departments (name) VALUES (?)", departments)

# Add users
users = [("Alice",), ("Bob",), ("Charlie",)]
cursor.executemany("INSERT INTO users (name) VALUES (?)", users)

conn.commit()
conn.close()

print("Sample data inserted into departments and users.")
