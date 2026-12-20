# ResiliScope

### A Controlled API Fault-Injection and Resilience Evaluation Platform for REST Services

ResiliScope is a Python-based web application designed to evaluate the resilience of REST APIs under controlled failure conditions. The platform simulates API faults and analyzes how resilience mechanisms respond to failures, delays, and unpredictable behavior.

## Project Overview

ResiliScope provides a controlled environment for studying API reliability, fault tolerance, and performance. It integrates fault injection, retry handling, circuit breaker logic, performance monitoring, and experiment history into an interactive web dashboard.

## Key Features

- REST API experiment execution
- Controlled fault injection
- Simulated response delays
- HTTP 500 server error simulation
- Random fault simulation
- Configurable retry mechanism
- Circuit Breaker with CLOSED, OPEN, and HALF-OPEN states
- Circuit Breaker recovery testing
- API performance metrics
- Success and failure rate analysis
- Average, minimum, maximum, and percentile response time measurements
- Interactive Flask dashboard
- Experiment history tracking
- SQLite database storage
- Automated testing using Pytest
- Live integration testing with a sample REST API

## Technologies Used

- Python
- Flask
- Requests
- SQLite
- HTML5
- CSS3
- JavaScript
- Bootstrap
- Pytest

## Project Structure

```text
ResiliScope/
├── app.py
├── run_sample_api.py
├── requirements.txt
├── pytest.ini
├── modules/
│   ├── circuit_breaker.py
│   ├── retry_handler.py
│   ├── fault_injector.py
│   ├── metrics_collector.py
│   ├── experiment_runner.py
│   └── sample_api.py
├── templates/
├── static/
│   ├── css/
│   └── js/
├── tests/
│   ├── test_circuit_breaker.py
│   ├── test_retry_handler.py
│   ├── test_fault_injector.py
│   └── test_experiment_runner.py
└── instance/
```

## Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd ResiliScope
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

### 1. Start the ResiliScope Dashboard

```bash
python app.py
```

Open the browser:

http://127.0.0.1:5000

### 2. Start the Sample API

In a separate terminal with the virtual environment activated:

```bash
python run_sample_api.py
```

The sample API runs at:

http://127.0.0.1:5001

## Testing

ResiliScope includes automated unit tests and live integration experiments.

### Automated Testing

The automated test suite validates the core resilience components.

```bash
pytest
```

**Latest automated test result:**

- Total Tests: 28
- Passed: 28
- Failed: 0

### Live Integration Experiments

| Experiment | Requests | Success Rate | Failure Rate | Final Circuit Breaker State |
|---|---:|---:|---:|---|
| Normal API Integration Test | 5 | 100% | 0% | CLOSED |
| Circuit Breaker Activation Test | 10 | 0% | 100% | OPEN |
| Retry Delay Test | 5 | 100% | 0% | CLOSED |
| Random Fault Test | 10 | 100% | 0% | CLOSED |

### Random Fault Experiment Metrics

- Total Requests: 10
- Success Rate: 100%
- Total Retries: 8
- Average Response Time: 1025.88 ms
- Maximum Response Time: 3079.35 ms
- Final Circuit Breaker State: CLOSED

These results demonstrate the behavior of the resilience mechanisms under controlled local test conditions.

## Project Status

**Phase 1 – Core Development and Live Integration Testing: Completed**

Implemented and verified:

- Interactive dashboard
- API experiment execution
- Fault injection
- Retry mechanism
- Circuit Breaker implementation
- Performance metrics collection
- Experiment history
- SQLite storage
- 28 automated tests
- Live integration experiments

## Disclaimer

ResiliScope is intended for educational and research purposes only. Experiments should be performed exclusively against locally hosted sample APIs or systems for which explicit testing authorization has been obtained.
