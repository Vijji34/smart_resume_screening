from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import joblib
import os
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "your_secret_key"

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load trained ML model
MODEL_PATH = "models/model.joblib"
model = joblib.load(MODEL_PATH)

# Database helper
def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# ================= Login Page =================
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()
        user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        conn.close()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            return redirect(url_for("dashboard"))
        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")

# ================= Register Page =================

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()
        existing_user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()

        if existing_user:
            conn.close()
            return render_template("register.html", error="Username already exists")

        hashed_password = generate_password_hash(password, method="pbkdf2:sha256")
        conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_password))
        conn.commit()
        conn.close()

        return redirect(url_for("login"))

    return render_template("register.html")

# ================= Dashboard Page =================
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))

    prediction = None
    rating = None
    suggestions = []
    if request.method == "POST":
        file = request.files["resume"]
        field = request.form.get("field") 
        if file:
            filename = secure_filename(file.filename)
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            file.save(filepath)

            # Extract text based on file type
            if filename.endswith(".pdf"):
                from PyPDF2 import PdfReader
                reader = PdfReader(filepath)
                resume_text = "".join([page.extract_text() for page in reader.pages])
            elif filename.endswith(".docx"):
                from docx import Document
                doc = Document(filepath)
                resume_text = "\n".join([para.text for para in doc.paragraphs])
            else:  # assume text file
                try:
                    with open(filepath, "r", encoding="utf-8") as f:
                        resume_text = f.read()
                except UnicodeDecodeError:
                    with open(filepath, "r", encoding="latin-1") as f:
                        resume_text = f.read()

            # Predict category
            prediction = model.predict([resume_text])[0]
             # ================= Extra Features =================
            import random
            rating = random.randint(5, 10)  # random rating for now

            if field == "fullstack":
                suggestions = ["Add more React projects", "Include backend API experience"]
            elif field == "machinelearning":
                suggestions = ["Add ML algorithms experience", "Show Kaggle projects"]
            elif field == "datascience":
                suggestions = ["Include data visualization projects", "Add SQL queries"]
            elif field == "devops":
                suggestions = ["Add CI/CD experience", "Include Docker & Kubernetes"]

    return render_template("dashboard.html", prediction=prediction, rating=rating, suggestions=suggestions)


# ================= Profile Page =================
@app.route("/profile")
def profile():
    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()
    user = conn.execute("SELECT * FROM users WHERE id = ?", (session["user_id"],)).fetchone()
    conn.close()
    return render_template("profile.html", user=user)

# ================= Logout =================
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
