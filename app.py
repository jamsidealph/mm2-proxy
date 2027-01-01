@app.route("/upload", methods=["POST"])
def upload():
    data = request.get_data()
    r = requests.post(WEBHOOK, data=data, headers={"Content-Type": "application/json"})
    return f"discord:{r.status_code}:{r.text[:100]}", 200
