
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to my DevOps CI/CD project",
        "status": "success"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })

@app.route("/api/users")
def users():
    return jsonify([
        {"id": 1, "name": "Shivam"},
        {"id": 2, "name": "Rahul"}
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
