
import pytest

from modules.fault_injector import FaultConfig, FaultInjector


def test_default_configuration():
    injector = FaultInjector()

    config = injector.get_config()

    assert config["fault_type"] == "none"
    assert config["delay_seconds"] == 2.0
    assert config["failure_probability"] == 0.5


def test_valid_fault_types():
    for fault_type in ["none", "delay", "server_error", "random"]:
        injector = FaultInjector(
            FaultConfig(fault_type=fault_type)
        )

        assert injector.get_config()["fault_type"] == fault_type


def test_invalid_fault_type_raises_error():
    with pytest.raises(ValueError, match="Unsupported fault type"):
        FaultInjector(FaultConfig(fault_type="invalid"))


def test_delay_within_valid_range():
    injector = FaultInjector(
        FaultConfig(delay_seconds=5.0)
    )

    assert injector.get_config()["delay_seconds"] == 5.0


@pytest.mark.parametrize("delay", [-1, 11])
def test_invalid_delay_raises_error(delay):
    with pytest.raises(ValueError, match="Delay must be between 0 and 10"):
        FaultInjector(FaultConfig(delay_seconds=delay))


def test_failure_probability_valid_range():
    injector = FaultInjector(
        FaultConfig(failure_probability=0.8)
    )

    assert injector.get_config()["failure_probability"] == 0.8


@pytest.mark.parametrize("probability", [-0.1, 1.1])
def test_invalid_failure_probability_raises_error(probability):
    with pytest.raises(
        ValueError,
        match="Failure probability must be between 0 and 1"
    ):
        FaultInjector(
            FaultConfig(failure_probability=probability)
        )


def test_configure_updates_configuration():
    injector = FaultInjector()

    injector.configure(
        fault_type="random",
        delay_seconds=3.0,
        failure_probability=0.9
    )

    config = injector.get_config()

    assert config["fault_type"] == "random"
    assert config["delay_seconds"] == 3.0
    assert config["failure_probability"] == 0.9


def test_configure_rejects_invalid_configuration():
    injector = FaultInjector()

    with pytest.raises(ValueError):
        injector.configure(fault_type="invalid")
