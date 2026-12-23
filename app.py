
from flask import (
    Flask,
    render_template,
    jsonify,
    request,
    make_response
)
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse
from datetime import datetime
import csv
import io
import json

import config
from modules import database
from modules.experiment_runner import ExperimentRunner


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = config.SECRET_KEY
    app.config["DEBUG"] = config.DEBUG

    database.initialize_database()

    # -------------------------
    # Dashboard
    # -------------------------

    @app.route("/")
    def dashboard():
        stats = database.get_dashboard_stats()

        return render_template(
            "dashboard.html",
            stats=stats
        )

    # -------------------------
    # Application Status
    # -------------------------

    @app.route("/status")
    def status():
        return jsonify({
            "application": "ResiliScope",
            "status": "running",
            "version": "1.0.0"
        })

    # -------------------------
    # New Experiment
    # -------------------------

    @app.route("/new-experiment")
    def new_experiment():
        return render_template("new_experiment.html")

    # -------------------------
    # Experiment History
    # -------------------------

    @app.route("/history")
    def history():
        experiments = database.get_experiment_history()

        return render_template(
            "history.html",
            experiments=experiments
        )

    # -------------------------
    # Run Experiment
    # -------------------------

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

        fault_type = request.form.get(
            "fault_type",
            "none"
        )

        total_requests = int(
            request.form.get("total_requests", 10)
        )

        max_retries = int(
            request.form.get("max_retries", 3)
        )

        failure_threshold = int(
            request.form.get("failure_threshold", 3)
        )

        recovery_timeout = int(
            request.form.get("recovery_timeout", 10)
        )

        allowed_faults = [
            "none",
            "delay",
            "server_error",
            "random"
        ]

        if fault_type not in allowed_faults:
            return "Invalid fault type.", 400

        parsed_url = urlparse(target_url)

        if parsed_url.hostname not in [
            "127.0.0.1",
            "localhost"
        ]:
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

        updated_query = urlencode(
            query_parameters,
            doseq=True
        )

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

        circuit_breaker_state = result[
            "circuit_breaker_state"
        ]

        circuit_breaker_history = result[
            "circuit_breaker_history"
        ]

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

    # -------------------------
    # Advanced Analytics
    # -------------------------

    @app.route("/analytics")
    def analytics():
        analytics_data = database.get_analytics_data()

        stats = database.get_dashboard_stats()

        return render_template(
            "analytics.html",
            analytics_data=analytics_data,
            stats=stats
        )

    # -------------------------
    # Experiment Comparison
    # -------------------------

    @app.route("/compare", methods=["GET", "POST"])
    def compare_experiments():
        experiments = database.get_experiment_history()

        selected_experiments = []

        if request.method == "POST":
            experiment_ids = request.form.getlist(
                "experiment_ids"
            )

            try:
                experiment_ids = [
                    int(experiment_id)
                    for experiment_id in experiment_ids
                ]
            except ValueError:
                return "Invalid experiment selection.", 400

            if len(experiment_ids) != 2:
                return "Please select exactly two experiments.", 400

            if experiment_ids[0] == experiment_ids[1]:
                return "Please select two different experiments.", 400

            selected_experiments = (
                database.get_experiment_comparison(
                    experiment_ids
                )
            )

            if len(selected_experiments) != 2:
                return "Selected experiments could not be found.", 404

        return render_template(
            "compare.html",
            experiments=experiments,
            selected_experiments=selected_experiments
        )

    # -------------------------
    # Experiment Details
    # -------------------------

    @app.route("/experiment/<int:experiment_id>")
    def experiment_details(experiment_id):
        experiment = database.get_experiment_by_id(
            experiment_id
        )

        if experiment is None:
            return "Experiment not found.", 404

        try:
            metrics = json.loads(
                experiment.get("metrics_json") or "{}"
            )
        except json.JSONDecodeError:
            metrics = {}

        return render_template(
            "experiment_details.html",
            experiment=experiment,
            metrics=metrics
        )

    # -------------------------
    # Export Experiment
    # -------------------------

    @app.route(
        "/export/<int:experiment_id>/<export_format>"
    )
    def export_experiment(
        experiment_id,
        export_format
    ):
        experiment = database.get_experiment_by_id(
            experiment_id
        )

        if experiment is None:
            return "Experiment not found.", 404

        if export_format not in ["json", "csv"]:
            return "Unsupported export format.", 400

        try:
            metrics = json.loads(
                experiment.get("metrics_json") or "{}"
            )
        except json.JSONDecodeError:
            metrics = {}

        export_data = {
            "experiment_id": experiment["id"],
            "experiment_name": experiment["experiment_name"],
            "fault_type": experiment["fault_type"],
            "total_requests": experiment["total_requests"],
            "success_rate": experiment["success_rate"],
            "failure_rate": experiment["failure_rate"],
            "average_response_time": experiment[
                "average_response_time"
            ],
            "min_response_time": experiment[
                "min_response_time"
            ],
            "max_response_time": experiment[
                "max_response_time"
            ],
            "p95_response_time": experiment[
                "p95_response_time"
            ],
            "total_retries": experiment["total_retries"],
            "circuit_breaker_state": experiment[
                "circuit_breaker_state"
            ],
            "created_at": experiment["created_at"],
            "detailed_metrics": metrics
        }

        filename = (
            f"resiliscope_experiment_{experiment_id}"
        )

        # JSON Export
        if export_format == "json":
            response = make_response(
                json.dumps(
                    export_data,
                    indent=4
                )
            )

            response.headers[
                "Content-Type"
            ] = "application/json"

            response.headers[
                "Content-Disposition"
            ] = (
                f"attachment; filename={filename}.json"
            )

            return response

        # CSV Export
        output = io.StringIO()

        writer = csv.writer(output)

        writer.writerow([
            "Experiment ID",
            "Experiment Name",
            "Fault Type",
            "Total Requests",
            "Success Rate",
            "Failure Rate",
            "Average Response Time (ms)",
            "Minimum Response Time (ms)",
            "Maximum Response Time (ms)",
            "P95 Response Time (ms)",
            "Total Retries",
            "Circuit Breaker State",
            "Created At"
        ])

        writer.writerow([
            export_data["experiment_id"],
            export_data["experiment_name"],
            export_data["fault_type"],
            export_data["total_requests"],
            export_data["success_rate"],
            export_data["failure_rate"],
            export_data["average_response_time"],
            export_data["min_response_time"],
            export_data["max_response_time"],
            export_data["p95_response_time"],
            export_data["total_retries"],
            export_data["circuit_breaker_state"],
            export_data["created_at"]
        ])

        response = make_response(
            output.getvalue()
        )

        response.headers[
            "Content-Type"
        ] = "text/csv"

        response.headers[
            "Content-Disposition"
        ] = (
            f"attachment; filename={filename}.csv"
        )

        return response

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
