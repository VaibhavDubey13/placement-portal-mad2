
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)

# Allow requests from our Vue development server
CORS(app, resources={r"/api/*": {"origins": "http://localhost:5173"}})


@app.route("/")
def home():
    return jsonify({
        "message": "Placement Portal Backend is running!"
    })


@app.route("/api/health")
def health():
    return jsonify({
        "status": "success",
        "message": "Flask API is working correctly.",
        "application": "Placement Portal"
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
