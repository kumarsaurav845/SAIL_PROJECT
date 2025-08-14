import sqlite3

def init_db():
    conn = sqlite3.connect('instance/maintenance.db')
    c = conn.cursor()

    # Departments Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS departments (
            department_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            location TEXT
        )
    ''')

    # Users Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT,
            department_id INTEGER,
            FOREIGN KEY (department_id) REFERENCES departments(department_id)
        )
    ''')

    # Machines Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS machines (
            machine_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department_id INTEGER,
            install_date TEXT,
            FOREIGN KEY (department_id) REFERENCES departments(department_id)
        )
    ''')

    # Maintenance Logs Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS maintenance_logs (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            machine_id INTEGER,
            user_id INTEGER,
            date TEXT,
            description TEXT,
            FOREIGN KEY (machine_id) REFERENCES machines(machine_id),
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        )
    ''')

    # Parts Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS parts (
            part_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            machine_id INTEGER,
            quantity INTEGER,
            FOREIGN KEY (machine_id) REFERENCES machines(machine_id)
        )
    ''')

    # Maintenance Schedule Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS maintenance_schedule (
            schedule_id INTEGER PRIMARY KEY AUTOINCREMENT,
            machine_id INTEGER,
            scheduled_date TEXT,
            task TEXT,
            FOREIGN KEY (machine_id) REFERENCES machines(machine_id)
        )
    ''')

    # Audit Trail Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS audit_trail (
            audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
            action TEXT,
            timestamp TEXT,
            user_id INTEGER,
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        )
    ''')

    conn.commit()
    conn.close()
    print("✅ All tables created successfully in maintenance.db")
