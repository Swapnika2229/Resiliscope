
from flask import Flask, render_template, jsonify, request
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

import config
from modules import database
from modules.experiment_runner import ExperimentRunner


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = config.SECRET_KEY
    app.config["DEBUG"] = config.DEBUG

    database.initialize_database()

    @app.route("/")
    def dashboard():
        return render_template("dashboard.html")

    @app.route("/status")
    def status():
        return jsonify({
            "application": "ResiliScope",
            "status": "running",
            "version": "1.0.0"
        })

    @app.route("/new-experiment")
    def new_experiment():
        return render_template("new_experiment.html")

    @app.route("/history")
    def history():
        experiments = database.get_experiment_history()

        return render_template(
            "history.html",
            experiments=experiments
        )

    @app.route("/run-experiment", methods=["POST"])
    def run_experiment():
        experiment_name = request.form.get(
            "experiment_name",
            "Untitled Experiment"
        )

        target_url = request.form.get(
            "target_url",
            ""
        ).strip()

        fault_type = request.form.get("fault_type", "none")

        total_requests = int(request.form.get("total_requests", 10))
        max_retries = int(request.form.get("max_retries", 3))
        failure_threshold = int(request.form.get("failure_threshold", 3))
        recovery_timeout = int(request.form.get("recovery_timeout", 10))

        allowed_faults = [
            "none",
            "delay",
            "server_error",
            "random"
        ]

        if fault_type not in allowed_faults:
            return "Invalid fault type.", 400

        parsed_url = urlparse(target_url)

        if parsed_url.hostname not in ["127.0.0.1", "localhost"]:
            return "Only local ResiliScope APIs are allowed.", 400

        if parsed_url.scheme != "http":
            return "Use HTTP for the local sample API.", 400

        if not 1 <= total_requests <= 100:
            return "Requests must be between 1 and 100.", 400

        if not 0 <= max_retries <= 5:
            return "Retries must be between 0 and 5.", 400

        if not 1 <= failure_threshold <= 20:
            return "Failure threshold must be between 1 and 20.", 400

        if not 1 <= recovery_timeout <= 60:
            return "Recovery timeout must be between 1 and 60.", 400

        query_parameters = parse_qs(parsed_url.query)
        query_parameters["type"] = [fault_type]

        updated_query = urlencode(query_parameters, doseq=True)

        target_url = urlunparse(
            parsed_url._replace(query=updated_query)
        )

        runner = ExperimentRunner()

        result = runner.run_experiment(
            experiment_name=experiment_name,
            target_url=target_url,
            total_requests=total_requests,
            max_retries=max_retries,
            failure_threshold=failure_threshold,
            recovery_timeout=recovery_timeout
        )

        metrics = result["metrics"]
        circuit_breaker_state = result["circuit_breaker_state"]

        circuit_breaker_history = result["circuit_breaker_history"]

        from datetime import datetime

        for entry in circuit_breaker_history:
            entry["readable_time"] = datetime.fromtimestamp(
                entry["timestamp"]
            ).strftime("%d-%m-%Y %I:%M:%S %p")

        database.save_experiment(
            experiment_name=experiment_name,
            fault_type=fault_type,
            metrics=metrics,
            circuit_breaker_state=circuit_breaker_state
        )

        return render_template(
            "results.html",
            experiment_name=experiment_name,
            target_url=target_url,
            metrics=metrics,
            circuit_breaker_state=circuit_breaker_state,
            circuit_breaker_history=circuit_breaker_history
        )

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
