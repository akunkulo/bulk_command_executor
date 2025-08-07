import requests
import pdb
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/bulk_execute/')
def bulk_execute():
    url = "http://csmart-lnx:5007/command_executionBulk/cattunur"
    data = {
        "devices": [
            235
        ],
        "commands": [
            "sh lld neighbors"
        ]
    }
    headers = {
        "Authorization": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NTQ1OTE2MTUsInVzZXIiOiJha3Vua3VsbyJ9.Ceq3MaLeRUSx9QKSZXzLhag6AqhpvhVjM0TR-ek4rz8"
    }
    response = requests.post(url, json=data, headers=headers)
    pdb.set_trace()
    if response.status_code == 200:
        return jsonify(response.json()), 200
    else:
        return jsonify({"error": "Failed to execute commands"}), response.status_code
