-- schema.sql

CREATE TABLE departments (
    department_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

CREATE TABLE users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

CREATE TABLE machines (
    machine_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department_id INTEGER,
    assigned_user_id INTEGER,
    FOREIGN KEY(department_id) REFERENCES departments(department_id),
    FOREIGN KEY(assigned_user_id) REFERENCES users(user_id)
);
