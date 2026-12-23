
import time
import requests

from modules.retry_handler import RetryHandler
from modules.metrics_collector import MetricsCollector
from modules.circuit_breaker import (
    CircuitBreaker,
    CircuitBreakerOpenError
)


class ExperimentRunner:

    def __init__(self):
        self.metrics_collector = MetricsCollector()

    def run_experiment(
        self,
        experiment_name,
        target_url,
        total_requests=10,
        max_retries=3,
        failure_threshold=3,
        recovery_timeout=10
    ):
        self.metrics_collector.reset()

        retry_handler = RetryHandler(max_retries=max_retries)

        circuit_breaker = CircuitBreaker(
            failure_threshold=failure_threshold,
            recovery_timeout=recovery_timeout
        )

        for _ in range(total_requests):
            start_time = time.time()
            retry_count = 0
            success = False

            try:
                if not circuit_breaker.allow_request():
                    raise CircuitBreakerOpenError(
                        "Circuit breaker is OPEN. Request blocked."
                    )

                response = retry_handler.execute(
                    lambda: requests.get(target_url, timeout=5)
                )

                retry_count = retry_handler.get_retry_count()

                if response is not None and 200 <= response.status_code < 400:
                    success = True
                    circuit_breaker.record_success()
                else:
                    success = False
                    circuit_breaker.record_failure()

            except CircuitBreakerOpenError:
                success = False

            except requests.exceptions.RequestException:
                retry_count = retry_handler.get_retry_count()
                success = False
                circuit_breaker.record_failure()

            response_time = (time.time() - start_time) * 1000

            self.metrics_collector.record_result(
                success=success,
                response_time=response_time,
                retry_count=retry_count
            )

        metrics = self.metrics_collector.calculate_metrics()

        return {
            "experiment_name": experiment_name,
            "target_url": target_url,
            "metrics": metrics,
            "circuit_breaker_state": circuit_breaker.get_state(),
            "circuit_breaker_history": circuit_breaker.get_state_history()
        }
