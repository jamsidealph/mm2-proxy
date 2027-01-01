from flask import Flask, request, redirect
import requests, os

app = Flask(__name__)
WEBHOOK = os.environ.get(
    "WEBHOOK",
    "https://discord.com/api/webhooks/1586416906825629797/0bXCJmug30lZZkHvQF8PJA5bnBqrWZneUkzoEx6XtYH1_dbaqTQCS6-uO69nka9iFD7G"
)

@app.route("/upload", methods=["POST"])
def upload():
    data = request.get_data()
    r = requests.post(WEBHOOK, data=data, headers={"Content-Type": "application/json"})
    print("discord status:", r.status_code, r.text[:200])
    return f"discord:{r.status_code}:{r.text[:100]}", 200

@app.route("/join/<place_id>/<job_id>")
def join(place_id, job_id):
    return redirect(f"roblox://experiences/start?placeId={place_id}&gameInstanceId={job_id}")

@app.route("/")
def home():
    return "ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
