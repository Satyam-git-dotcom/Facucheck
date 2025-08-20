from flask import Flask, jsonify, render_template, request, redirect
import os
import json
from datetime import datetime

app = Flask(__name__)
STATUS_FILE = 'faculty_status.json'

def load_status():
    if not os.path.exists(STATUS_FILE):
        return {}
    with open(STATUS_FILE, 'r') as f:
        return json.load(f)

def save_status(status_data):
    with open(STATUS_FILE, 'w') as f:
        json.dump(status_data, f, indent=4)

@app.route('/status/<faculty_id>')
def check_status(faculty_id):
    status_data = load_status()
    faculty_info = status_data.get(faculty_id)

    if not faculty_info:
        return f"No data found for {faculty_id}", 404

    return render_template(
        'status.html',
        faculty_id=faculty_id,
        faculty_name=faculty_info["name"],
        status=str(faculty_info["status"]),
        last_updated=faculty_info.get("lastUpdated", "Unknown")
    )

@app.route('/toggle/<faculty_id>', methods=['GET', 'POST'])
def toggle_status(faculty_id):
    status_data = load_status()
    faculty_info = status_data.get(faculty_id)

    if not faculty_info:
        return f"No data found for {faculty_id}", 404

    if request.method == 'POST':
        # Toggle status
        faculty_info["status"] = 0 if faculty_info["status"] == 1 else 1
        faculty_info["lastUpdated"] = datetime.utcnow().isoformat() + "Z"
        status_data[faculty_id] = faculty_info
        save_status(status_data)
        return redirect(f'/toggle/{faculty_id}')

    return render_template(
        'toggle.html',
        faculty_id=faculty_id,
        faculty_name=faculty_info["name"],
        status=str(faculty_info["status"]),
        last_updated=faculty_info.get("lastUpdated", "Unknown")
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)