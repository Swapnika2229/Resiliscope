
import pytest
import requests
from unittest.mock import Mock

from modules.retry_handler import RetryHandler


def test_successful_request_without_retry():
    response = Mock()
    response.status_code = 200

    handler = RetryHandler(max_retries=3, retry_delay=0)

    result = handler.execute(lambda: response)

    assert result.status_code == 200
    assert handler.get_retry_count() == 0


def test_server_error_retries_until_success():
    responses = [
        Mock(status_code=500),
        Mock(status_code=502),
        Mock(status_code=200),
    ]

    handler = RetryHandler(max_retries=3, retry_delay=0)

    result = handler.execute(lambda: responses.pop(0))

    assert result.status_code == 200
    assert handler.get_retry_count() == 2


def test_server_error_exhausts_all_retries():
    response = Mock(status_code=500)

    handler = RetryHandler(max_retries=2, retry_delay=0)

    result = handler.execute(lambda: response)

    assert result.status_code == 500
    assert handler.get_retry_count() == 2


def test_request_exception_retries_until_success():
    attempts = {"count": 0}

    def mock_request():
        attempts["count"] += 1

        if attempts["count"] < 3:
            raise requests.exceptions.ConnectionError("Connection failed")

        response = Mock(status_code=200)
        return response

    handler = RetryHandler(max_retries=3, retry_delay=0)

    result = handler.execute(mock_request)

    assert result.status_code == 200
    assert handler.get_retry_count() == 2


def test_request_exception_raises_after_retries():
    def mock_request():
        raise requests.exceptions.Timeout("Request timed out")

    handler = RetryHandler(max_retries=2, retry_delay=0)

    with pytest.raises(requests.exceptions.Timeout):
        handler.execute(mock_request)

    assert handler.get_retry_count() == 2


def test_retry_count_resets_for_new_execution():
    response = Mock(status_code=200)

    handler = RetryHandler(max_retries=2, retry_delay=0)

    handler.execute(lambda: response)

    assert handler.get_retry_count() == 0
