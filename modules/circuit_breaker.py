
import time
from enum import Enum


class CircuitState(Enum):
    CLOSED = "CLOSED"
    OPEN = "OPEN"
    HALF_OPEN = "HALF-OPEN"


class CircuitBreakerOpenError(Exception):
    """Raised when the circuit breaker blocks a request."""
    pass


class CircuitBreaker:
    def __init__(
        self,
        failure_threshold=3,
        recovery_timeout=10,
        success_threshold=2
    ):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.success_threshold = success_threshold

        self.failure_count = 0
        self.success_count = 0

        self.state = CircuitState.CLOSED
        self.last_failure_time = None

        self.half_open_request_in_flight = False

        self.state_history = [
            {
                "state": self.state.value,
                "timestamp": time.time()
            }
        ]

    def _change_state(self, new_state):
        if self.state != new_state:
            self.state = new_state

            self.state_history.append({
                "state": self.state.value,
                "timestamp": time.time()
            })

    def allow_request(self):
        if self.state == CircuitState.CLOSED:
            return True

        if self.state == CircuitState.OPEN:
            if (
                self.last_failure_time is not None
                and time.time() - self.last_failure_time
                >= self.recovery_timeout
            ):
                self._change_state(CircuitState.HALF_OPEN)
                self.success_count = 0
                self.half_open_request_in_flight = False
            else:
                return False

        if self.state == CircuitState.HALF_OPEN:
            if not self.half_open_request_in_flight:
                self.half_open_request_in_flight = True
                return True

            return False

        return False

    def record_success(self):
        if self.state == CircuitState.HALF_OPEN:
            self.half_open_request_in_flight = False
            self.success_count += 1

            if self.success_count >= self.success_threshold:
                self.failure_count = 0
                self.success_count = 0
                self.last_failure_time = None
                self._change_state(CircuitState.CLOSED)

        elif self.state == CircuitState.CLOSED:
            self.failure_count = 0

    def record_failure(self):
        self.failure_count += 1
        self.last_failure_time = time.time()

        if self.state == CircuitState.HALF_OPEN:
            self.success_count = 0
            self.half_open_request_in_flight = False
            self._change_state(CircuitState.OPEN)

        elif (
            self.state == CircuitState.CLOSED
            and self.failure_count >= self.failure_threshold
        ):
            self._change_state(CircuitState.OPEN)

    def get_state(self):
        return self.state.value

    def get_state_history(self):
        return list(self.state_history)

    def reset(self):
        self.failure_count = 0
        self.success_count = 0
        self.last_failure_time = None
        self.half_open_request_in_flight = False

        self._change_state(CircuitState.CLOSED)
