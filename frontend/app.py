from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:5000")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/tag", methods=["POST"])
def tag_text():
    data = request.get_json()
    text = data.get("text", "")
    try:
        resp = requests.post(f"{BACKEND_URL}/tag", json={"text": text})
        return jsonify(resp.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
