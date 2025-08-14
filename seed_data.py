import sqlite3

# Connect to your existing database
conn = sqlite3.connect('maintenance.db')
cursor = conn.cursor()

# Insert sample departments
cursor.execute("INSERT INTO departments (name) VALUES ('Mechanical')")
cursor.execute("INSERT INTO departments (name) VALUES ('Electrical')")
cursor.execute("INSERT INTO departments (name) VALUES ('Production')")

# Insert sample users
cursor.execute("INSERT INTO users (name, email, role) VALUES ('John Doe', 'john@example.com', 'Technician')")
cursor.execute("INSERT INTO users (name, email, role) VALUES ('Jane Smith', 'jane@example.com', 'Engineer')")

# Save changes and close connection
conn.commit()
conn.close()

print("Sample departments and users inserted successfully.")
