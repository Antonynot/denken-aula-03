from flask import Flask, jsonify
import os
import psycopg

app = Flask(__name__)
DB_HOST = os.getenv("DB_HOST", "postgres")
DB_NAME = os.getenv("DB_NAME", "factory")
DB_USER = os.getenv("DB_USER", "factory")
DB_PASSWORD = os.getenv("DB_PASSWORD", "factory")


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response

def get_connection():
    return psycopg.connect(host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD)

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/dashboard")
def dashboard():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT name, board_serial, result, duration_seconds FROM stations ORDER BY id")
            rows = cur.fetchall()

    stations = [{
        "name": row[0],
        "board_serial": row[1],
        "result": row[2],
        "duration_seconds": row[3]
    } for row in rows]

    return jsonify({
        "line": {"name": "Line A", "status": "running"},
        "summary": {"boards_today": len(stations), "active_stations": len(stations)},
        "stations": stations,
        "meta": {
            "api_version": "v3",
            "notes": "Backward-compatible response restored after the failed update."
        }
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
