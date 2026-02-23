from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/")
def index():
    return jsonify({"status": "ok", "message": "DevSecOps app running"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
