import sqlite3

conn = sqlite3.connect('maintenance.db')
cursor = conn.cursor()

print("Departments:")
for row in cursor.execute("SELECT * FROM departments"):
    print(row)

print("\nUsers:")
for row in cursor.execute("SELECT * FROM users"):
    print(row)

conn.close()

