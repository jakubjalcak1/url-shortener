import sqlite3
import random
import string
from flask import Flask, request, redirect, render_template, abort

app = Flask(__name__)
DB = "urls.db"

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS urls (
                code TEXT PRIMARY KEY,
                original TEXT NOT NULL
            )
        """)

def generate_code(length=6):
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars, k=length))

@app.route("/", methods=["GET", "POST"])
def index():
    short_url = None
    error = None

    if request.method == "POST":
        original = request.form.get("url", "").strip()
        if not original.startswith(("http://", "https://")):
            error = "URL musí začínať s http:// alebo https://"
        else:
            with get_db() as conn:
                code = generate_code()
                while conn.execute("SELECT 1 FROM urls WHERE code = ?", (code,)).fetchone():
                    code = generate_code()
                conn.execute("INSERT INTO urls (code, original) VALUES (?, ?)", (code, original))
            short_url = request.host_url + code

    return render_template("index.html", short_url=short_url, error=error)

@app.route("/<code>")
def redirect_url(code):
    with get_db() as conn:
        row = conn.execute("SELECT original FROM urls WHERE code = ?", (code,)).fetchone()
    if row is None:
        abort(404)
    return redirect(row["original"])

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
