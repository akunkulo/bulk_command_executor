import requests
import re
import pdb
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/bulk_execute', methods=['GET'])
def bulk_execute(machine_id=None):
    url = "http://csmart-lnx:5007/command_executionBulk/cattunur"
    # pdb.set_trace()
    machine_id = request.args.get('machine_id', '235')
    data = {
        "devices": [
            machine_id
        ],
        "commands": [
            "sh lld neighbors"
        ]
    }
    headers = {
        "Authorization": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NTQ1OTE2MTUsInVzZXIiOiJha3Vua3VsbyJ9.Ceq3MaLeRUSx9QKSZXzLhag6AqhpvhVjM0TR-ek4rz8"
    }
    response = requests.post(url, json=data, headers=headers)

    if response.status_code == 200:
        cmd_output = response.json().get(machine_id).get("data").get("sh lld neighbors")
        # Extract everything from start until first "Device ID"
        device_info = create_device_summary(cmd_output, machine_id)
        return jsonify(device_info), 200
    else:
        return jsonify({"error": "Failed to execute commands"}), response.status_code


def create_device_summary(cmd_output=None, main_device=None):
    match = re.search(r'Device ID.*', cmd_output, flags=re.DOTALL)
    mapping={}
    cleaned_output = match.group() if match else cmd_output
    cleaned_output = cleaned_output.split("\n")[1:-2] # Skip the first line which is not needed since it's the headers
    cleaned_output = list(filter(None, cleaned_output))  # Remove empty strings
    for dev_info in cleaned_output:
        tmp = dev_info.strip().split()
        print(tmp)
        if tmp[0] not in mapping:
            mapping[tmp[0]] = {
                tmp[1]: tmp[-1]
            }
        else:
            mapping[tmp[0]].update({
                tmp[1]: tmp[-1]
            })
    return {
        main_device: mapping
    }