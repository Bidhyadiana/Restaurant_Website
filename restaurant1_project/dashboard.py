from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

BLOCKCHAIN_JSON = "blockchain_log.json"

@app.route("/")
def index():
    try:
        with open(BLOCKCHAIN_JSON, "r") as f:
            blocks = json.load(f)
    except:
        blocks = []

    approved = []
    blocked = []

    for block in blocks:
        for txn in block.get('transactions', []):
            entry = {
                "index": block['index'],
                "ip": txn['ip'],
                "status": txn['status'],
                "step": txn['step'],
                "timestamp": txn['timestamp'],
                "hash": block['hash']
            }
            if txn['status'] == "approved":
                approved.append(entry)
            else:
                blocked.append(entry)
    return render_template("dashboard.html", approved=approved, blocked=blocked)

# API endpoint for ajax/fetch
@app.route("/api/blocks")
def api_blocks():
    try:
        with open(BLOCKCHAIN_JSON, "r") as f:
            blocks = json.load(f)
    except:
        blocks = []
    return jsonify(blocks)

if __name__ == "__main__":
    app.run(debug=True)
