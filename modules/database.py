
import sqlite3
import json
from datetime import datetime

import config


def get_connection():
    config.DATABASE.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(config.DATABASE)
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS experiments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            experiment_name TEXT NOT NULL,
            fault_type TEXT NOT NULL,
            total_requests INTEGER DEFAULT 0,
            success_rate REAL DEFAULT 0,
            failure_rate REAL DEFAULT 0,
            average_response_time REAL DEFAULT 0,
            min_response_time REAL DEFAULT 0,
            max_response_time REAL DEFAULT 0,
            p95_response_time REAL DEFAULT 0,
            total_retries INTEGER DEFAULT 0,
            circuit_breaker_state TEXT DEFAULT 'CLOSED',
            metrics_json TEXT,
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_experiment(experiment_name, fault_type, metrics,
                    circuit_breaker_state="CLOSED"):

    connection = get_connection()

    connection.execute("""
        INSERT INTO experiments (
            experiment_name,
            fault_type,
            total_requests,
            success_rate,
            failure_rate,
            average_response_time,
            min_response_time,
            max_response_time,
            p95_response_time,
            total_retries,
            circuit_breaker_state,
            metrics_json,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        experiment_name,
        fault_type,
        metrics.get("total_requests", 0),
        metrics.get("success_rate", 0),
        metrics.get("failure_rate", 0),
        metrics.get("average_response_time", 0),
        metrics.get("min_response_time", 0),
        metrics.get("max_response_time", 0),
        metrics.get("p95_response_time", 0),
        metrics.get("total_retries", 0),
        circuit_breaker_state,
        json.dumps(metrics),
        datetime.now().isoformat(timespec="seconds")
    ))

    connection.commit()
    connection.close()


def get_experiment_history():
    connection = get_connection()

    rows = connection.execute("""
        SELECT *
        FROM experiments
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return [dict(row) for row in rows]
