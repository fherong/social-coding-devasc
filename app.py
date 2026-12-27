from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "social-coding-api"}), 200


@app.route("/version", methods=["GET"])
def version():
    return jsonify({"version": "1.0.0", "branch": "main"}), 200


@app.route("/team", methods=["GET"])
def team():
    return jsonify({
        "project": "DEVASC Social Coding App",
        "members": ["Lead", "Backend", "DevOps", "NetDevOps"],
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)