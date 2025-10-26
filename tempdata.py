
from flask import Flask, request, jsonify
def temp_data():
    return {
        "site_id": "SITE-001",
        "voltage": 230.5,
        "current": 11.2,
        "temperature": 36.7,
        "timestamp": "2025-10-25T10:00:00Z"
    }

app = Flask(__name__)
def main_post_data():
    data = temp_data()
    print("Posting data to server:", data)
    response_status = 200  # Simulated response status
    if response_status == 200:
        print("✅ Data posted successfully")
    else:
        print("❌ Failed to post data")

@app.route("/telemetry", methods=["POST"])
def post_method():
    main_post_data()
    return jsonify({"message": "Data posted"}), 200


@app.route("/get/telemetry", methods=["GET"])
def get_method():
    data = temp_data()
    return jsonify(data), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)