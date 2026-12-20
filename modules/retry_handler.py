
import time
import requests


class RetryHandler:

    def __init__(self, max_retries=3, retry_delay=1):
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.retry_count = 0

    def execute(self, request_function):
        self.retry_count = 0

        for attempt in range(self.max_retries + 1):

            try:
                response = request_function()

                # Retry for server-side errors
                if response.status_code >= 500:
                    if attempt < self.max_retries:
                        self.retry_count += 1
                        time.sleep(self.retry_delay * (2 ** attempt))
                        continue

                return response

            except requests.exceptions.RequestException:

                if attempt < self.max_retries:
                    self.retry_count += 1
                    time.sleep(self.retry_delay * (2 ** attempt))
                else:
                    raise

        return None

    def get_retry_count(self):
        return self.retry_count
