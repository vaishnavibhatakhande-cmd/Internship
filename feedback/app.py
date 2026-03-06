from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute('CREATE TABLE IF NOT EXISTS feedback (name TEXT, message TEXT)')
    conn.close()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    message = request.form['message']

    conn = sqlite3.connect('database.db')
    conn.execute('INSERT INTO feedback (name, message) VALUES (?, ?)', (name, message))
    conn.commit()
    conn.close()

    return "Feedback Submitted Successfully!"

@app.route('/feedbacks')
def feedbacks():
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM feedback")
    data = cur.fetchall()
    conn.close()

    return render_template('feedbacks.html', data=data)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)