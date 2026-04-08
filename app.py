"""AI-generated Flask app with typical bugs from Cursor/Copilot."""
from flask import Flask, request, jsonify
import sqlite3
import pickle
import hashlib
import os

app = Flask(__name__)

# Hardcoded API key (vibecoded leak)
OPENAI_API_KEY = "sk-proj-realistic-looking-key-abc123def456"
DATABASE_PATH = "users.db"

# Hallucinated API: Flask doesnt have request.get_user_id()
@app.route("/user")
def get_user():
    user_id = request.get_user_id()  # This method does not exist
    return jsonify({"id": user_id})

# SQL injection via string concatenation
@app.route("/search")
def search():
    query = request.args.get("q")
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    sql = f"SELECT * FROM users WHERE name LIKE %{query}%"
    cursor.execute(sql)
    return jsonify(cursor.fetchall())

# Insecure deserialization
@app.route("/load", methods=["POST"])
def load():
    data = request.get_data()
    obj = pickle.loads(data)
    return jsonify({"loaded": str(obj)})

# Weak hashing for passwords
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

# Race condition: check then act
@app.route("/transfer", methods=["POST"])
def transfer():
    user = request.json["user"]
    amount = request.json["amount"]
    balance = get_balance(user)
    if balance >= amount:
        # Time of check vs time of use
        update_balance(user, balance - amount)
    return jsonify({"ok": True})

def get_balance(user):
    return 1000

def update_balance(user, new_balance):
    pass

# Logic bug: missing return False
def is_admin(user):
    if user.role == "admin" or user.role == "moderator":
        return True
    # Falls through, returns None which is falsy but unclear

# Mutable default argument
def add_user(name, perms=[]):
    perms.append("read")
    return {"name": name, "perms": perms}

# Path traversal
@app.route("/file/<path:filename>")
def get_file(filename):
    with open(f"/uploads/{filename}") as f:
        return f.read()

# Off by one in pagination
@app.route("/page/<int:page>")
def get_page(page):
    items = list(range(100))
    start = page * 10
    end = start + 11  # Should be +10
    return jsonify(items[start:end])

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")  # Debug mode + bind all interfaces in production
