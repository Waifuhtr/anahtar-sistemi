
from flask import Flask, jsonify
import json
from datetime import datetime

app = Flask(__name__)

def check_key(key):
    with open('keys.json', 'r') as f:
        keys = json.load(f)

    if key in keys:
        expiration_date_str = keys[key]
        expiration_date = datetime.fromisoformat(expiration_date_str)

        if datetime.now() < expiration_date:
            return "ACCESS GRANTED"
        else:
            return "ACCESS DENIED: Key has expired."
    else:
        return "ACCESS DENIED: Key not found."

@app.route('/check_key/<key>')
def api_check_key(key):
    result = check_key(key)
    return jsonify({"status": result})

if __name__ == '__main__':
    app.run(debug=True)
