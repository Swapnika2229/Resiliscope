
from unittest.mock import Mock, patch

from modules.experiment_runner import ExperimentRunner


@patch("modules.experiment_runner.requests.get")
def test_experiment_runner_successful_requests(mock_get):
    mock_get.return_value = Mock(status_code=200)

    runner = ExperimentRunner()

    result = runner.run_experiment(
        experiment_name="Successful Requests Test",
        target_url="http://test-api.local",
        total_requests=5,
        max_retries=0
    )

    metrics = result["metrics"]

    assert metrics["total_requests"] == 5
    assert metrics["success_count"] == 5
    assert metrics["failure_count"] == 0
    assert metrics["success_rate"] == 100.0
    assert result["circuit_breaker_state"] == "CLOSED"


@patch("modules.experiment_runner.requests.get")
def test_experiment_runner_server_errors_open_circuit(mock_get):
    mock_get.return_value = Mock(status_code=500)

    runner = ExperimentRunner()

    result = runner.run_experiment(
        experiment_name="Circuit Breaker Integration Test",
        target_url="http://test-api.local",
        total_requests=5,
        max_retries=0,
        failure_threshold=2
    )

    metrics = result["metrics"]

    assert metrics["total_requests"] == 5
    assert metrics["failure_count"] == 5
    assert metrics["success_count"] == 0
    assert result["circuit_breaker_state"] == "OPEN"


@patch("modules.experiment_runner.requests.get")
def test_experiment_runner_records_retries(mock_get):
    mock_get.side_effect = [
        Mock(status_code=500),
        Mock(status_code=200)
    ]

    runner = ExperimentRunner()

    result = runner.run_experiment(
        experiment_name="Retry Integration Test",
        target_url="http://test-api.local",
        total_requests=1,
        max_retries=1,
        failure_threshold=3
    )

    metrics = result["metrics"]

    assert metrics["total_requests"] == 1
    assert metrics["success_count"] == 1
    assert metrics["total_retries"] == 1


@patch("modules.experiment_runner.requests.get")
def test_experiment_runner_records_connection_failures(mock_get):
    import requests

    mock_get.side_effect = requests.exceptions.ConnectionError(
        "Connection failed"
    )

    runner = ExperimentRunner()

    result = runner.run_experiment(
        experiment_name="Connection Failure Test",
        target_url="http://test-api.local",
        total_requests=3,
        max_retries=0,
        failure_threshold=2
    )

    metrics = result["metrics"]

    assert metrics["total_requests"] == 3
    assert metrics["failure_count"] == 3
    assert result["circuit_breaker_state"] == "OPEN"


@patch("modules.experiment_runner.requests.get")
def test_experiment_runner_returns_circuit_breaker_history(mock_get):
    mock_get.return_value = Mock(status_code=500)

    runner = ExperimentRunner()

    result = runner.run_experiment(
        experiment_name="History Integration Test",
        target_url="http://test-api.local",
        total_requests=3,
        max_retries=0,
        failure_threshold=2
    )

    history = result["circuit_breaker_history"]

    states = [entry["state"] for entry in history]

    assert states[0] == "CLOSED"
    assert "OPEN" in states
