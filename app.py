from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__, template_folder='templates')
app.config['DATABASE'] = os.path.join(os.getcwd(), 'instance', 'maintenance.db')


def get_db_connection():
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/add_machine', methods=['GET', 'POST'])
def add_machine():
    conn = sqlite3.connect('maintenance.db')
    cursor = conn.cursor()

    if request.method == 'POST':
        name = request.form['name']
        model = request.form['model']
        department_id = request.form['department_id']
        assigned_user_id = request.form['assigned_user_id']
        purchase_date = request.form['purchase_date']

        cursor.execute('''
            INSERT INTO machines (name, model, department_id, assigned_user_id, purchase_date)
            VALUES (?, ?, ?, ?, ?)
        ''', (name, model, department_id, assigned_user_id, purchase_date))

        conn.commit()
        conn.close()
        return redirect('/machines')

    # This part fetches department and user data for the dropdowns
    cursor.execute('SELECT department_id, name FROM departments')
    departments = cursor.fetchall()

    cursor.execute('SELECT user_id, name FROM users')
    users = cursor.fetchall()

    conn.close()

    return render_template('add_machine.html', departments=departments, users=users)


    machines = conn.execute(
    '''
    SELECT m.machine_id, m.name, m.model, d.name as department, u.name as assigned_user
    FROM machines m
    JOIN departments d ON m.department_id = d.department_id
    JOIN users u ON m.assigned_user_id = u.user_id
    '''
).fetchall()

    
    conn.close()
    return render_template('add_machine.html', departments=departments, machines=machines)


@app.route('/audit_trail')
def audit_trail():
    conn = get_db_connection()
    trail = conn.execute('SELECT * FROM audit_trail ORDER BY timestamp DESC').fetchall()
    conn.close()
    return render_template('audit_trail.html', trail=trail)


@app.route("/departments", methods=["GET", "POST"])
def departments():
    conn = get_db_connection()
    
    if request.method == "POST":
        name = request.form["name"]
        if name:
            conn.execute("INSERT INTO departments (name) VALUES (?)", (name,))
            conn.commit()
            conn.execute(
                "INSERT INTO audit_trail (user, action) VALUES (?, ?)",
                ("Admin", f"Added department: {name}")
            )
            conn.commit()

    departments = conn.execute("SELECT * FROM departments").fetchall()
    conn.close()
    return render_template("departments.html", departments=departments)

@app.route("/users", methods=["GET", "POST"])
def users():
    conn = get_db_connection()

    if request.method == "POST":
        name = request.form["name"]
        role = request.form["role"]
        if name and role:
            conn.execute("INSERT INTO users (name, role) VALUES (?, ?)", (name, role))
            conn.commit()
            conn.execute(
                "INSERT INTO audit_trail (user, action) VALUES (?, ?)",
                ("Admin", f"Added user: {name} ({role})")
            )
            conn.commit()

    users = conn.execute("SELECT * FROM users").fetchall()
    conn.close()
    return render_template("users.html", users=users)
 
@app.route('/add_sample_departments')
def add_sample_departments():
    conn = get_db_connection()
    cursor = conn.cursor()

    departments = ['Mechanical', 'Electrical', 'Production', 'Maintenance', 'IT']
    for dept in departments:
        cursor.execute("INSERT INTO departments (name) VALUES (?)", (dept,))

    conn.commit()
    conn.close()
    return "Sample departments added!"



if __name__ == '__main__':
    app.run(debug=True)
