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

    workstations = [{
        "station_name": row[0],
        "serial": row[1],
        "final_result": row[2],
        "test_time_seconds": row[3]
    } for row in rows]

    return jsonify({
        "production_line": {"title": "Line A", "state": "running"},
        "metrics": {"units_today": len(workstations), "stations_online": len(workstations)},
        "workstations": workstations
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
