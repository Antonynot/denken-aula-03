from flask import Flask, jsonify
import os
import psycopg2

app = Flask(__name__)

@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response

def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "postgres"),
        dbname=os.getenv("DB_NAME", "factorydb"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres")
    )

@app.route("/api/status")
def status():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT station, status FROM production_status ORDER BY station")
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return jsonify([{"station": r[0], "status": r[1]} for r in rows])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
