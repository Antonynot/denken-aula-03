from flask import Flask, jsonify

app = Flask(__name__)


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


@app.route("/api")
def api():
    return jsonify({"items": [{"name": "A", "quantity": 1}], "version": "v3"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
