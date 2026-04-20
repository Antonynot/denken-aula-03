from flask import Flask, render_template_string
import requests
import os

app = Flask(__name__)

TEMPLATE = "<h1>Status</h1>{% for i in items %}<p>{{i.station}} - {{i.status}}</p>{% endfor %}"

@app.route("/")
def home():
    api = os.getenv("API_URL", "http://api:5000/api/status")
    data = requests.get(api).json()
    return render_template_string(TEMPLATE, items=data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
