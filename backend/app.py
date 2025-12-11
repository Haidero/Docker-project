from flask import Flask, request, jsonify
from classifier import tag_text
import os

app = Flask(__name__)

# This is the endpoint called by the frontend (via the proxy)
@app.route("/tag", methods=["POST"])
def tag_text_endpoint():
    data = request.get_json()
    text = data.get("text", "")
    if not text:
        return jsonify({"error": "No text provided"}), 400

    # Execute the actual keyword tagging logic
    result = tag_text(text) 
    return jsonify(result)

@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)