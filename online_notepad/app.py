from flask import Flask, request, jsonify
from flask_cors import CORS
import json, os

app = Flask(__name__)
CORS(app)

DATA_FILE = "notepad.json"

# Load or create storage
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump({}, f)

def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

@app.post("/save")
def save_note():
    data = request.json
    password = data.get("password")
    note = data.get("note")

    if not password:
        return jsonify({"error": "No password"}), 400

    notes = load_data()
    notes[password] = note  # simple mapping: password → note
    save_data(notes)
    return jsonify({"ok": True})

@app.get("/load")
def load_note():
    password = request.args.get("password")
    notes = load_data()
    note = notes.get(password, "")
    return jsonify({"note": note})

if __name__ == "__main__":
    app.run(debug=True)
