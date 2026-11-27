
import os
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "LIFE ASSISTANT AI is running!"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Message is empty"}), 400

    api_key = os.environ.get("GROQ_API_KEY")

    if not api_key:
        return jsonify({"error": "AI key is not configured"}), 500

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {
                        "role": "system",
                        "content": "You are LIFE ASSISTANT, a helpful personal AI assistant. Reply in the user's language."
                    },
                    {"role": "user", "content": message}
                ],
                "temperature": 0.7
            },
            timeout=60
        )

        response.raise_for_status()
        result = response.json()

        answer = result["choices"][0]["message"]["content"]
        return jsonify({"reply": answer})

    except requests.RequestException:
        return jsonify({"error": "AI service is temporarily unavailable"}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
