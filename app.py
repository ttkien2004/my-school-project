from flask import Flask, Response
import requests

app = Flask(__name__)

@app.route("/")
def home():
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    r = requests.get("https://www.chess.com", headers=headers)
    return Response(r.text, content_type="text/html")
