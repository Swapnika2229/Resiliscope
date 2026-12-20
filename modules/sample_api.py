
from flask import Flask, jsonify, request
import time
import random

sample_api = Flask(__name__)


@sample_api.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "ResiliScope Sample API"
    }), 200


@sample_api.route("/api/data", methods=["GET"])
def get_data():
    return jsonify({
        "message": "Sample API request successful",
        "data": {
            "project": "ResiliScope",
            "purpose": "API Resilience Evaluation"
        }
    }), 200


@sample_api.route("/api/fault", methods=["GET"])
def simulated_fault():
    fault_type = request.args.get("type", "none")

    if fault_type == "delay":
        delay = float(request.args.get("seconds", 2))
        delay = max(0, min(delay, 10))

        time.sleep(delay)

        return jsonify({
            "message": "Simulated delay completed",
            "delay_seconds": delay
        }), 200

    elif fault_type == "server_error":
        return jsonify({
            "error": "Simulated Internal Server Error"
        }), 500

    elif fault_type == "random":
        if random.random() < 0.5:
            return jsonify({
                "error": "Simulated random failure"
            }), 500

        return jsonify({
            "message": "Random request succeeded"
        }), 200

    elif fault_type == "none":
        return jsonify({
            "message": "No fault applied"
        }), 200

    return jsonify({
        "error": "Invalid fault type",
        "available_faults": [
            "none",
            "delay",
            "server_error",
            "random"
        ]
    }), 400
