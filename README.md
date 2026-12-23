# ResiliScope

### Controlled API Fault Injection & Resilience Evaluation Platform

[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite)](https://www.sqlite.org/)
[![Pytest](https://img.shields.io/badge/Testing-Pytest-green?logo=pytest)](https://pytest.org/)
[![Tests](https://img.shields.io/badge/Tests-28%20Passed-brightgreen)](https://pytest.org/)

ResiliScope is a Python-based web application designed to evaluate the resilience of REST APIs under controlled failure conditions. It simulates API faults and analyzes how resilience mechanisms respond to failures, delays, and unpredictable behavior.

The platform integrates fault injection, retry handling, circuit breaker logic, performance monitoring, experiment comparison, and experiment history into an interactive web dashboard.

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [System Architecture](#system-architecture)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [Testing](#testing)
- [Sample Experiment Results](#sample-experiment-results)
- [Project Status](#project-status)
- [Future Enhancements](#future-enhancements)
- [Disclaimer](#disclaimer)

---

## Overview

Modern REST APIs may experience server failures, network delays, and unpredictable responses. ResiliScope provides a controlled environment to study these scenarios and evaluate the effectiveness of API resilience mechanisms.

The platform enables users to execute experiments, configure fault scenarios, analyze performance metrics, and review historical experiment results.

### Objectives

- Evaluate REST API behavior under simulated failures.
- Analyze retry mechanisms and circuit breaker behavior.
- Measure API performance and response time.
- Track and compare resilience experiments.
- Provide an interactive platform for API reliability analysis.

---

## Application Screenshots
ResiliScope
Controlled API Fault Injection & Resilience Evaluation Platform
Python Flask SQLite Pytest Tests

ResiliScope is a Python-based web application designed to evaluate the resilience of REST APIs under controlled failure conditions. It simulates API faults and analyzes how resilience mechanisms respond to failures, delays, and unpredictable behavior.

The platform integrates fault injection, retry handling, circuit breaker logic, performance monitoring, experiment comparison, and experiment history into an interactive web dashboard.

Table of Contents
Overview
Key Features
System Architecture
Technologies Used
Project Structure
Installation
Running the Application
Testing
Sample Experiment Results
Project Status
Future Enhancements
Disclaimer
Overview
Modern REST APIs may experience server failures, network delays, and unpredictable responses. ResiliScope provides a controlled environment to study these scenarios and evaluate the effectiveness of API resilience mechanisms.

The platform enables users to execute experiments, configure fault scenarios, analyze performance metrics, and review historical experiment results.

Objectives
Evaluate REST API behavior under simulated failures.
Analyze retry mechanisms and circuit breaker behavior.
Measure API performance and response time.
Track and compare resilience experiments.
Provide an interactive platform for API reliability analysis.
Application Screenshots
1. ResiliScope Dashboard
ResiliScope Dashboard

2. Configure Resilience Experiment
New Experiment - Configuration

New Experiment - Additional Configuration

3. Experiment History & Management
Experiment History

4. Performance Analytics Dashboard
Analytics Overview

Analytics Details

5. Resilience Experiment Comparison
Experiment Comparison

Comparison Metrics

Key Features
API Experiment Management
REST API experiment execution.
Configurable request parameters.
Experiment history tracking.
Detailed experiment result views.
Experiment comparison functionality.
Fault Injection
Controlled HTTP 500 server error simulation.
Simulated response delays.
Random fault simulation.
Configurable fault scenarios.
Resilience Mechanisms
Configurable retry mechanism.
Circuit Breaker implementation.
CLOSED, OPEN, and HALF-OPEN states.
Circuit Breaker activation and recovery testing.
Performance Analytics
Total request analysis.
Success and failure rate calculation.
Average response time.
Minimum and maximum response time.
Percentile response time measurements.
Total retry analysis.
Interactive analytics dashboard.
Data Management
SQLite database integration.
Persistent experiment records.
Historical experiment analysis.
Testing
Automated unit testing using Pytest.
Core resilience component validation.
Live integration testing with a locally hosted sample REST API.
System Architecture
User

Flask Web Dashboard

Experiment Runner

Fault Injector

Retry Handler

Circuit Breaker

Sample REST API

Metrics Collector

SQLite Database

Experiment History

Analytics Dashboard

Experiment Comparison





The system follows a modular architecture in which the Flask application manages user interactions and experiment execution, while dedicated modules handle fault injection, retries, circuit breaker behavior, metrics collection, and persistence.

Technologies Used
Technology	Purpose
Python	Core application logic
Flask	Web application framework
Requests	REST API communication
SQLite	Experiment data storage
HTML5	Web page structure
CSS3	Dashboard styling
JavaScript	Interactive frontend behavior
Bootstrap	Responsive UI components
Pytest	Automated testing
Project Structure
ResiliScope/
â”œâ”€â”€ app.py
â”œâ”€â”€ run_sample_api.py
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ pytest.ini
â”‚
â”œâ”€â”€ modules/
â”‚   â”œâ”€â”€ circuit_breaker.py
â”‚   â”œâ”€â”€ retry_handler.py
â”‚   â”œâ”€â”€ fault_injector.py
â”‚   â”œâ”€â”€ metrics_collector.py
â”‚   â”œâ”€â”€ experiment_runner.py
â”‚   â””â”€â”€ sample_api.py
â”‚
â”œâ”€â”€ templates/
â”‚   â”œâ”€â”€ base.html
â”‚   â”œâ”€â”€ dashboard.html
â”‚   â”œâ”€â”€ new_experiment.html
â”‚   â”œâ”€â”€ history.html
â”‚   â”œâ”€â”€ experiment_details.html
â”‚   â”œâ”€â”€ compare.html
â”‚   â””â”€â”€ analytics.html
â”‚
â”œâ”€â”€ static/
â”‚   â”œâ”€â”€ css/
â”‚   â””â”€â”€ js/
â”‚
â”œâ”€â”€ tests/
â”‚   â”œâ”€â”€ test_circuit_breaker.py
â”‚   â”œâ”€â”€ test_retry_handler.py
â”‚   â”œâ”€â”€ test_fault_injector.py
â”‚   â””â”€â”€ test_experiment_runner.py
â”‚
â””â”€â”€ instance/

Installation
Prerequisites
Python 3.12
Git
Web browser
1. Clone the Repository
git clone https://github.com/Swapnika2229/Resiliscope.git
cd Resiliscope

2. Create a Virtual Environment
python -m venv venv

3. Activate the Virtual Environment
For Windows PowerShell:

.\venv\Scripts\Activate.ps1

4. Install Dependencies
pip install -r requirements.txt

Running the Application
ResiliScope uses two locally hosted services: the web dashboard and the sample REST API.

Start the Dashboard
python app.py

Open the dashboard in your browser:

http://127.0.0.1:5000

Start the Sample REST API
Open a separate terminal, activate the virtual environment, and execute:

python run_sample_api.py

The sample API runs at:

http://127.0.0.1:5001

You can now execute resilience experiments through the ResiliScope dashboard.

Testing
ResiliScope includes automated unit tests and live integration experiments.

Automated Test Suite
Run the test suite using:

python -m pytest -v

Latest Test Results
Metric	Result
Total Tests	28
Passed	28
Failed	0
Test Framework	Pytest
All 28 automated tests passed during the latest verification.

Live Integration Experiments
The following experiments were conducted against the locally hosted sample API.

Experiment	Requests	Success Rate	Failure Rate	Final Circuit Breaker State
Normal API Integration Test	5	100%	0%	CLOSED
Circuit Breaker Activation Test	10	0%	100%	OPEN
Retry Delay Test	5	100%	0%	CLOSED
Random Fault Test	10	100%	0%	CLOSED
Random Fault Experiment Metrics
Metric	Value
Total Requests	10
Success Rate	100%
Total Retries	8
Average Response Time	1025.88 ms
Maximum Response Time	3079.35 ms
Final Circuit Breaker State	CLOSED
These results demonstrate the behavior of the implemented resilience mechanisms under controlled local testing conditions.

Project Status
Phase 1 â€” Core Development and Live Integration Testing: Completed

Implemented and verified:

Interactive Flask dashboard.
API experiment execution.
Controlled fault injection.
Retry mechanism.
Circuit Breaker implementation.
Performance metrics collection.
Experiment history management.
SQLite data storage.
Experiment comparison.
Analytics dashboard.
28 automated tests.
Live integration experiments.
Future Enhancements
Potential future improvements include:

Additional fault injection strategies.
Support for external authorized REST API endpoints.
Advanced resilience scoring.
More detailed performance visualization.
Exportable experiment reports.
Disclaimer
ResiliScope is intended for educational and research purposes only.

Experiments should be performed exclusively against locally hosted sample APIs or systems for which explicit testing authorization has been obtained. Unauthorized testing of third-party systems is not permitted.

Author
Swapnika Mohanty

GitHub: Swapnika2229

ResiliScope â€” API Resilience Evaluation Platform


### 1. ResiliScope Dashboard
![ResiliScope Dashboard](Resiliscope_ss/01-dashboard.png)

### 2. Configure Resilience Experiment
![New Experiment - Configuration](Resiliscope_ss/02-new-experiment-top.png)

![New Experiment - Additional Configuration](Resiliscope_ss/03-new-experiment-bottom.png)

### 3. Experiment History & Management
![Experiment History](Resiliscope_ss/04-experiment-history.png)

### 4. Performance Analytics Dashboard
![Analytics Overview](Resiliscope_ss/05-analytics-overview.png)

![Analytics Details](Resiliscope_ss/06-analytics-details.png)

### 5. Resilience Experiment Comparison
![Experiment Comparison](Resiliscope_ss/07-experiment-comparison.png)

![Comparison Metrics](Resiliscope_ss/08-comparison-metrics.png)

---

## Key Features

### API Experiment Management
- REST API experiment execution.
- Configurable request parameters.
- Experiment history tracking.
- Detailed experiment result views.
- Experiment comparison functionality.

### Fault Injection
- Controlled HTTP 500 server error simulation.
- Simulated response delays.
- Random fault simulation.
- Configurable fault scenarios.

### Resilience Mechanisms
- Configurable retry mechanism.
- Circuit Breaker implementation.
- CLOSED, OPEN, and HALF-OPEN states.
- Circuit Breaker activation and recovery testing.

### Performance Analytics
- Total request analysis.
- Success and failure rate calculation.
- Average response time.
- Minimum and maximum response time.
- Percentile response time measurements.
- Total retry analysis.
- Interactive analytics dashboard.

### Data Management
- SQLite database integration.
- Persistent experiment records.
- Historical experiment analysis.

### Testing
- Automated unit testing using Pytest.
- Core resilience component validation.
- Live integration testing with a locally hosted sample REST API.

---

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Flask Web Dashboard]
    B --> C[Experiment Runner]

    C --> D[Fault Injector]
    C --> E[Retry Handler]
    C --> F[Circuit Breaker]

    D --> G[Sample REST API]
    E --> G
    F --> G

    G --> H[Metrics Collector]
    H --> I[SQLite Database]

    I --> J[Experiment History]
    I --> K[Analytics Dashboard]
    I --> L[Experiment Comparison]
```

The system follows a modular architecture in which the Flask application manages user interactions and experiment execution, while dedicated modules handle fault injection, retries, circuit breaker behavior, metrics collection, and persistence.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Flask | Web application framework |
| Requests | REST API communication |
| SQLite | Experiment data storage |
| HTML5 | Web page structure |
| CSS3 | Dashboard styling |
| JavaScript | Interactive frontend behavior |
| Bootstrap | Responsive UI components |
| Pytest | Automated testing |

---

## Project Structure

```text
ResiliScope/
â”œâ”€â”€ app.py
â”œâ”€â”€ run_sample_api.py
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ pytest.ini
â”‚
â”œâ”€â”€ modules/
â”‚   â”œâ”€â”€ circuit_breaker.py
â”‚   â”œâ”€â”€ retry_handler.py
â”‚   â”œâ”€â”€ fault_injector.py
â”‚   â”œâ”€â”€ metrics_collector.py
â”‚   â”œâ”€â”€ experiment_runner.py
â”‚   â””â”€â”€ sample_api.py
â”‚
â”œâ”€â”€ templates/
â”‚   â”œâ”€â”€ base.html
â”‚   â”œâ”€â”€ dashboard.html
â”‚   â”œâ”€â”€ new_experiment.html
â”‚   â”œâ”€â”€ history.html
â”‚   â”œâ”€â”€ experiment_details.html
â”‚   â”œâ”€â”€ compare.html
â”‚   â””â”€â”€ analytics.html
â”‚
â”œâ”€â”€ static/
â”‚   â”œâ”€â”€ css/
â”‚   â””â”€â”€ js/
â”‚
â”œâ”€â”€ tests/
â”‚   â”œâ”€â”€ test_circuit_breaker.py
â”‚   â”œâ”€â”€ test_retry_handler.py
â”‚   â”œâ”€â”€ test_fault_injector.py
â”‚   â””â”€â”€ test_experiment_runner.py
â”‚
â””â”€â”€ instance/
```

---

## Installation

### Prerequisites

- Python 3.12
- Git
- Web browser

### 1. Clone the Repository

```bash
git clone https://github.com/Swapnika2229/Resiliscope.git
cd Resiliscope
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

ResiliScope uses two locally hosted services: the web dashboard and the sample REST API.

### Start the Dashboard

```bash
python app.py
```

Open the dashboard in your browser:

**http://127.0.0.1:5000**

### Start the Sample REST API

Open a separate terminal, activate the virtual environment, and execute:

```bash
python run_sample_api.py
```

The sample API runs at:

**http://127.0.0.1:5001**

You can now execute resilience experiments through the ResiliScope dashboard.

---

## Testing

ResiliScope includes automated unit tests and live integration experiments.

### Automated Test Suite

Run the test suite using:

```bash
python -m pytest -v
```

### Latest Test Results

| Metric | Result |
|---|---:|
| Total Tests | 28 |
| Passed | 28 |
| Failed | 0 |
| Test Framework | Pytest |

All 28 automated tests passed during the latest verification.

### Live Integration Experiments

The following experiments were conducted against the locally hosted sample API.

| Experiment | Requests | Success Rate | Failure Rate | Final Circuit Breaker State |
|---|---:|---:|---:|---|
| Normal API Integration Test | 5 | 100% | 0% | CLOSED |
| Circuit Breaker Activation Test | 10 | 0% | 100% | OPEN |
| Retry Delay Test | 5 | 100% | 0% | CLOSED |
| Random Fault Test | 10 | 100% | 0% | CLOSED |

### Random Fault Experiment Metrics

| Metric | Value |
|---|---:|
| Total Requests | 10 |
| Success Rate | 100% |
| Total Retries | 8 |
| Average Response Time | 1025.88 ms |
| Maximum Response Time | 3079.35 ms |
| Final Circuit Breaker State | CLOSED |

These results demonstrate the behavior of the implemented resilience mechanisms under controlled local testing conditions.

---

## Project Status

**Phase 1 â€” Core Development and Live Integration Testing: Completed**

Implemented and verified:

- Interactive Flask dashboard.
- API experiment execution.
- Controlled fault injection.
- Retry mechanism.
- Circuit Breaker implementation.
- Performance metrics collection.
- Experiment history management.
- SQLite data storage.
- Experiment comparison.
- Analytics dashboard.
- 28 automated tests.
- Live integration experiments.

---

## Future Enhancements

Potential future improvements include:

- Additional fault injection strategies.
- Support for external authorized REST API endpoints.
- Advanced resilience scoring.
- More detailed performance visualization.
- Exportable experiment reports.

---

## Disclaimer

ResiliScope is intended for educational and research purposes only.

Experiments should be performed exclusively against locally hosted sample APIs or systems for which explicit testing authorization has been obtained. Unauthorized testing of third-party systems is not permitted.

---

## Author

**Swapnika Mohanty**

GitHub: [Swapnika2229](https://github.com/Swapnika2229)

**ResiliScope â€” API Resilience Evaluation Platform**

