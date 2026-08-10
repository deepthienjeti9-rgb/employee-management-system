from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect('employees.db')
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            department TEXT NOT NULL,
            position TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


@app.route('/', methods=['GET', 'POST'])
def home():

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        department = request.form['department']
        position = request.form['position']

        conn = get_db()
        conn.execute(
            'INSERT INTO employees (name, email, department, position) VALUES (?, ?, ?, ?)',
            (name, email, department, position)
        )
        conn.commit()
        conn.close()

        return redirect('/')

    conn = get_db()
    employees = conn.execute('SELECT * FROM employees').fetchall()
    conn.close()

    return render_template('index.html', employees=employees)


@app.route('/delete/<int:index>')
def delete_employee(index):
    conn = get_db()
    conn.execute('DELETE FROM employees WHERE id = ?', (index,))
    conn.commit()
    conn.close()

    return redirect('/')
@app.route('/edit/<int:index>', methods=['GET', 'POST'])
def edit_employee(index):
    conn = get_db()

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        department = request.form['department']
        position = request.form['position']

        conn.execute(
            'UPDATE employees SET name = ?, email = ?, department = ?, position = ? WHERE id = ?',
            (name, email, department, position, index)
        )
        conn.commit()
        conn.close()

        return redirect('/')

    employee = conn.execute(
        'SELECT * FROM employees WHERE id = ?', (index,)
    ).fetchone()

    conn.close()

    return render_template('edit.html', employee=employee)


if __name__ == '__main__':
    create_table()
    app.run(host="0.0.0.0", port=5000, debug=True)