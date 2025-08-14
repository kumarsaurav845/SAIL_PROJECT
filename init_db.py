import sqlite3
import os

DB_FILE = 'maintenance_log.db'

# Delete if old DB exists (optional)
if os.path.exists(DB_FILE):
    os.remove(DB_FILE)

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

# Create departments table
cursor.execute('''
CREATE TABLE IF NOT EXISTS departments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
)
''')

# Create users table
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department_id INTEGER,
    FOREIGN KEY (department_id) REFERENCES departments(id)
)
''')

# Create machines table
cursor.execute('''
CREATE TABLE IF NOT EXISTS machines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department_id INTEGER,
    assigned_user_id INTEGER,
    location TEXT,
    purchase_date TEXT,
    status TEXT,
    FOREIGN KEY (department_id) REFERENCES departments(id),
    FOREIGN KEY (assigned_user_id) REFERENCES users(id)
)
''')

# Add sample departments
cursor.executemany('INSERT INTO departments (name) VALUES (?)', [
    ('Mechanical',), ('Electrical',), ('IT',), ('Production',)
])

# Add sample users
cursor.executemany('INSERT INTO users (name, department_id) VALUES (?, ?)', [
    ('Alice', 1), ('Bob', 2), ('Charlie', 3), ('David', 4)
])

conn.commit()
conn.close()

print("✅ Database initialized and sample data inserted.")
