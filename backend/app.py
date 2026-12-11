from flask import Flask, jsonify, request
from flask_cors import CORS
import json
from backend.database import init_db, connection

app = Flask(__name__)
CORS(app)  # Restrict allowed origins before deployment.
init_db()

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "project": "BioSentinel", "mode": "development"})

@app.get("/api/summary")
def summary():
    with connection() as conn:
        count = conn.execute("SELECT COUNT(*) FROM events").fetchone()[0]
    return jsonify({"events": count})

@app.post("/api/events")
def add_event():
    data = request.get_json(silent=True) or {}
    modality = str(data.get("modality", "")).strip()
    features = data.get("features", {})
    if not modality or not isinstance(features, dict):
        return jsonify({"error": "Provide modality and a features object."}), 400
    with connection() as conn:
        conn.execute("INSERT INTO events(user_id, modality, features_json) VALUES (?, ?, ?)",
                     (str(data.get("user_id", "demo-user")), modality, json.dumps(features)))
    return jsonify({"message": "Event stored"}), 201

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
