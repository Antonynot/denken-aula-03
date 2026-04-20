from flask import Flask, render_template
import os

app = Flask(__name__)
API_BASE_URL = os.getenv("API_BASE_URL", "http://api:8000")

@app.route("/")
def index():
    return render_template("index.html", api_base_url=API_BASE_URL)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
