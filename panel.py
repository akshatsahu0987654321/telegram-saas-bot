from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

DB = "bot.db"

@app.route("/")
def home():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    users = c.execute("SELECT * FROM users").fetchall()
    orders = c.execute("SELECT * FROM orders").fetchall()

    conn.close()

    return render_template("dashboard.html", users=users, orders=orders)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)