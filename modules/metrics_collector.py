
import statistics


class MetricsCollector:

    def __init__(self):
        self.results = []

    def record_result(self, success, response_time, retry_count=0):
        self.results.append({
            "success": bool(success),
            "response_time": float(response_time),
            "retry_count": int(retry_count)
        })

    def calculate_metrics(self):

        total = len(self.results)

        if total == 0:
            return {
                "total_requests": 0,
                "success_count": 0,
                "failure_count": 0,
                "success_rate": 0,
                "failure_rate": 0,
                "average_response_time": 0,
                "min_response_time": 0,
                "max_response_time": 0,
                "p95_response_time": 0,
                "total_retries": 0
            }

        success_count = sum(
            1 for result in self.results if result["success"]
        )

        failure_count = total - success_count

        response_times = sorted(
            result["response_time"] for result in self.results
        )

        p95_index = max(0, int(0.95 * total) - 1)

        return {
            "total_requests": total,
            "success_count": success_count,
            "failure_count": failure_count,
            "success_rate": round((success_count / total) * 100, 2),
            "failure_rate": round((failure_count / total) * 100, 2),
            "average_response_time": round(
                statistics.mean(response_times), 2
            ),
            "min_response_time": round(min(response_times), 2),
            "max_response_time": round(max(response_times), 2),
            "p95_response_time": round(
                response_times[p95_index], 2
            ),
            "total_retries": sum(
                result["retry_count"] for result in self.results
            )
        }

    def reset(self):
        self.results.clear()
