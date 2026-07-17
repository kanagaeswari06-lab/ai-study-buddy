import os
from openai import OpenAI
import sqlite3
import markdown
from flask import Flask, render_template, request, jsonify, redirect, session

app = Flask(__name__)

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
)

app.secret_key = "kanaga123"
# Database Create
def create_database():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname TEXT,
        email TEXT UNIQUE,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()

create_database()

# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Login Page
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            session["fullname"] = user[1]
            return redirect("/dashboard")
        else:
            return "❌ Invalid Email or Password"

    return render_template("login.html")


# Register Page
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users(fullname, email, password) VALUES (?, ?, ?)",
                (fullname, email, password)
            )
            conn.commit()
            conn.close()
            return redirect("/dashboard")

        except sqlite3.IntegrityError:
            conn.close()
            return "❌ Email already exists!"

    return render_template("register.html")


# Dashboard
@app.route("/dashboard")
def dashboard():
    if "fullname" not in session:
        return redirect("/login")

    return render_template("dashboard.html", name=session["fullname"])
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/chat", methods=["GET", "POST"])
def chat():

    if "chat_history" not in session:
        session["chat_history"] = []

    if request.method == "POST":

        user_message = request.form["question"]
        subject = request.form["subject"]

        try:
            response = client.chat.completions.create(
                model="google/gemini-2.5-flash",
                messages=[
    {
        "role": "system",
        "content": (
            f"You are an expert {subject} tutor. "
            "Always give:\n"
            "1. Short definition\n"
            "2. Simple explanation\n"
            "3. Bullet points\n"
            "4. One example\n"
            "5. Short paragraphs"
        )
    },
    {
        "role": "user",
        "content": user_message
    }
],
    max_tokens=500

            )

            answer = response.choices[0].message.content
            answer = markdown.markdown(answer)
            history = session["chat_history"]
            history.append({
                "question": user_message,
                "answer": answer
            })

            session["chat_history"] = history

        except Exception as e:
            print("ERROR:", e)   
            history = session["chat_history"]
            history.append({
                "question": user_message,
                "answer": str(e)
            })
            session["chat_history"] = history

    return render_template(
        "chat.html",
        history=session["chat_history"]
    )
@app.route("/clear_chat")
def clear_chat():
    session["chat_history"] = []
    return redirect("/chat")
if __name__ == "__main__":
    app.run(debug=True)