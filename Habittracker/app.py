from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL

app = Flask(__name__)

# MySQL Config
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'vaishnavi'
app.config['MYSQL_DB'] = 'habittracker'

mysql = MySQL(app)

# HOME PAGE (Read)
@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM habits")
    habits = cur.fetchall()
    cur.close()
    return render_template('index.html', habits=habits)

# ADD
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO habits(name, description) VALUES(%s,%s)", (name, description))
        mysql.connection.commit()
        cur.close()
        return redirect(url_for('index'))
    return render_template('add.html')

# EDIT
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    cur = mysql.connection.cursor()
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        cur.execute("UPDATE habits SET name=%s, description=%s WHERE id=%s",
                    (name, description, id))
        mysql.connection.commit()
        
        cur.close()
        return redirect(url_for('index'))

    cur.execute("SELECT * FROM habits WHERE id=%s", (id,))
    habit = cur.fetchone()
    cur.close()
    return render_template('edit.html', habit=habit)

# DELETE
@app.route('/delete/<int:id>')
def delete(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM habits WHERE id=%s", (id,))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
