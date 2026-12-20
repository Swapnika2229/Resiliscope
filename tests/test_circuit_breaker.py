
import time

from modules.circuit_breaker import CircuitBreaker


def test_initial_state_is_closed():
    cb = CircuitBreaker()

    assert cb.get_state() == "CLOSED"


def test_circuit_opens_after_failure_threshold():
    cb = CircuitBreaker(failure_threshold=2)

    cb.record_failure()
    cb.record_failure()

    assert cb.get_state() == "OPEN"


def test_circuit_moves_to_half_open_after_timeout():
    cb = CircuitBreaker(
        failure_threshold=2,
        recovery_timeout=1,
    )

    cb.record_failure()
    cb.record_failure()

    time.sleep(1.1)

    assert cb.allow_request() is True
    assert cb.get_state() == "HALF-OPEN"


def test_circuit_closes_after_successful_recovery():
    cb = CircuitBreaker(
        failure_threshold=2,
        recovery_timeout=1,
        success_threshold=2,
    )

    cb.record_failure()
    cb.record_failure()

    time.sleep(1.1)

    cb.allow_request()
    cb.record_success()

    cb.allow_request()
    cb.record_success()

    assert cb.get_state() == "CLOSED"


def test_circuit_reopens_after_failed_recovery():
    cb = CircuitBreaker(
        failure_threshold=2,
        recovery_timeout=1,
        success_threshold=2,
    )

    cb.record_failure()
    cb.record_failure()

    time.sleep(1.1)

    cb.allow_request()
    cb.record_failure()

    assert cb.get_state() == "OPEN"


def test_circuit_history_tracks_state_changes():
    cb = CircuitBreaker(failure_threshold=2)

    cb.record_failure()
    cb.record_failure()

    history = cb.get_state_history()

    states = [entry["state"] for entry in history]

    assert states == ["CLOSED", "OPEN"]
