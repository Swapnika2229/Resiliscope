
from dataclasses import dataclass


@dataclass
class FaultConfig:
    fault_type: str = "none"
    delay_seconds: float = 2.0
    failure_probability: float = 0.5


class FaultInjector:
    SUPPORTED_FAULTS = {
        "none",
        "delay",
        "server_error",
        "random"
    }

    def __init__(self, config=None):
        self.config = config or FaultConfig()
        self.validate_config()

    def validate_config(self):
        if self.config.fault_type not in self.SUPPORTED_FAULTS:
            raise ValueError("Unsupported fault type.")

        if not 0 <= self.config.delay_seconds <= 10:
            raise ValueError("Delay must be between 0 and 10 seconds.")

        if not 0 <= self.config.failure_probability <= 1:
            raise ValueError("Failure probability must be between 0 and 1.")

    def configure(
        self,
        fault_type="none",
        delay_seconds=2.0,
        failure_probability=0.5
    ):
        self.config = FaultConfig(
            fault_type=fault_type,
            delay_seconds=delay_seconds,
            failure_probability=failure_probability
        )

        self.validate_config()

    def get_config(self):
        return {
            "fault_type": self.config.fault_type,
            "delay_seconds": self.config.delay_seconds,
            "failure_probability": self.config.failure_probability
        }
