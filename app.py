from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create database table
conn = sqlite3.connect('notes.db')

conn.execute('''
CREATE TABLE IF NOT EXISTS notes(
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT,
content TEXT
)
''')

conn.close()


@app.route('/', methods=['GET', 'POST'])
def home():

    if request.method == 'POST':

        title = request.form['title']
        content = request.form['content']

        conn = sqlite3.connect('notes.db')

        conn.execute(
            "INSERT INTO notes(title, content) VALUES (?, ?)",
            (title, content)
        )

        conn.commit()
        conn.close()

    conn = sqlite3.connect('notes.db')

    notes = conn.execute(
    "SELECT * FROM notes"
    ).fetchall()

    conn.close()

    return render_template('index.html', notes=notes)
@app.route('/delete/<int:id>')
def delete(id):

    conn = sqlite3.connect('notes.db')

    conn.execute(
        "DELETE FROM notes WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/edit/<int:id>')
def edit(id):

    return "Edit Feature Coming Soon"
if __name__ == '__main__':
    app.run(debug=True)