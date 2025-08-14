import sqlite3

conn = sqlite3.connect("instance/maintenance.db")
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(machines)")
columns = cursor.fetchall()

print("Machines Table Schema:")
for col in columns:
    print(col)

conn.close()
