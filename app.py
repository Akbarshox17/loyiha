
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)



def database():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ism TEXT NOT NULL,
            telefon TEXT NOT NULL,
            yonalish TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()



@app.route("/", methods=["GET", "POST"])
def asosiy():

    if request.method == "POST":

        ism = request.form["ism"]
        telefon = request.form["telefon"]
        yonalish = request.form["yonalish"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO users (ism, telefon, yonalish)
            VALUES (?, ?, ?)
        """, (ism, telefon, yonalish))

        conn.commit()
        conn.close()

        return redirect("/")

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users ORDER BY id DESC")
    odamlar = cursor.fetchall()

    conn.close()

    return render_template("base.html", odamlar=odamlar)


if __name__ == "__main__":
    database()
    app.run(debug=True)