from flask import Flask, jsonify
import os, psycopg2

app = Flask(__name__)

@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


def conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST","postgres"),
        dbname="jobsdb",
        user="postgres",
        password="postgres"
    )

@app.route("/api/jobs")
def jobs():
    c = conn()
    cur = c.cursor()
    cur.execute("SELECT job_name FROM job_log ORDER BY id DESC LIMIT 5")
    rows = cur.fetchall()
    return jsonify([r[0] for r in rows])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
