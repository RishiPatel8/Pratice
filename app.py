from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
import os

app = Flask(__name__)

MONGO_URI = os.getenv(
    "MONGO_URI",
    "mongodb://localhost:27017/studentdb"
)

client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000
)

db = client["studentdb"]
students = db["students"]


@app.route("/")
def home():
    all_students = list(students.find())
    return render_template(
        "index.html",
        students=all_students
    )


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()

    if not name or not email:
        return "Name and email are required", 400

    students.insert_one({
        "name": name,
        "email": email
    })

    return redirect(url_for("home"))


@app.route("/health")
def health():
    client.admin.command("ping")
    return {"status": "healthy"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)