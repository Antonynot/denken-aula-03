from flask import Flask
import requests
app = Flask(__name__)
@app.route("/")
def home():
    try:
        data = requests.get("http://api:5000/api").json()
        return str(data["items"])
    except:
        return "error"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=8000)
