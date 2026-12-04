from flask import Flask, request, redirect
import sqlite3
import os
from html import escape

app = Flask(__name__)

DB_PATH = "/data/notes.db"


def init_db():
    os.makedirs("/data", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():

    conn = sqlite3.connect(DB_PATH)

    notes = conn.execute(
        "SELECT id, content FROM notes ORDER BY id DESC"
    ).fetchall()

    conn.close()

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Docker Notes Application</title>

        <style>
            body {
                background: #e6e6fa;
                font-family: Arial;
                text-align: center;
                padding: 50px;
            }

            .container {
                background: white;
                padding: 30px;
                max-width: 500px;
                margin: auto;
                border-radius: 15px;
            }

            input {
                padding: 12px;
                width: 65%;
            }

            button {
                padding: 12px;
                background: #5555aa;
                color: white;
                border: none;
                cursor: pointer;
            }

            li {
                padding: 8px;
                text-align: left;
            }
        </style>

    </head>

    <body>

        <div class="container">

            <h1>My Docker Notes</h1>

            <p>Welcome to my containerized application!</p>

            <form action="/add" method="POST">

                <input
                    type="text"
                    name="content"
                    placeholder="Write your note..."
                    maxlength="500"
                    required
                >

                <button type="submit">Add Note</button>

            </form>

            <h3>Saved Notes</h3>

            <ul>
    """

    for note in notes:
        html += f"<li>{escape(note[1])}</li>"

    html += """
            </ul>

            <p>Powered by Python, Flask and Docker</p>

        </div>

    </body>
    </html>
    """

    return html


@app.route("/add", methods=["POST"])
def add():

    content = request.form.get("content", "").strip()

    if content and len(content) <= 500:

        conn = sqlite3.connect(DB_PATH)

        conn.execute(
            "INSERT INTO notes (content) VALUES (?)",
            (content,)
        )

        conn.commit()
        conn.close()

    return redirect("/")


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
