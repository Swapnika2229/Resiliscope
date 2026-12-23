
import sqlite3
import json
from datetime import datetime
from contextlib import closing

import config


def get_connection():
    config.DATABASE.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(config.DATABASE)
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    with closing(get_connection()) as connection:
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


def save_experiment(
    experiment_name,
    fault_type,
    metrics,
    circuit_breaker_state="CLOSED"
):
    with closing(get_connection()) as connection:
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


def get_experiment_history():
    with closing(get_connection()) as connection:
        rows = connection.execute("""
            SELECT *
            FROM experiments
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]


def get_dashboard_stats():
    with closing(get_connection()) as connection:
        stats = connection.execute("""
            SELECT
                COUNT(*) AS total_experiments,
                COALESCE(SUM(total_requests), 0) AS total_requests,
                COALESCE(SUM(total_retries), 0) AS total_retries,

                CASE
                    WHEN SUM(total_requests) > 0
                    THEN SUM(success_rate * total_requests)
                         / SUM(total_requests)
                    ELSE 0
                END AS success_rate,

                CASE
                    WHEN SUM(total_requests) > 0
                    THEN SUM(failure_rate * total_requests)
                         / SUM(total_requests)
                    ELSE 0
                END AS failure_rate,

                CASE
                    WHEN SUM(total_requests) > 0
                    THEN SUM(average_response_time * total_requests)
                         / SUM(total_requests)
                    ELSE 0
                END AS average_response_time

            FROM experiments
        """).fetchone()

        return dict(stats)


def get_experiment_by_id(experiment_id):
    with closing(get_connection()) as connection:
        row = connection.execute("""
            SELECT *
            FROM experiments
            WHERE id = ?
        """, (experiment_id,)).fetchone()

        return dict(row) if row else None


def get_analytics_data():
    with closing(get_connection()) as connection:
        rows = connection.execute("""
            SELECT
                id,
                experiment_name,
                fault_type,
                total_requests,
                success_rate,
                failure_rate,
                average_response_time,
                total_retries,
                circuit_breaker_state,
                created_at
            FROM experiments
            ORDER BY id ASC
        """).fetchall()

        return [dict(row) for row in rows]


def get_experiment_comparison(experiment_ids):
    if not experiment_ids or len(experiment_ids) < 2:
        return []

    with closing(get_connection()) as connection:
        placeholders = ",".join(
            "?" for _ in experiment_ids
        )

        rows = connection.execute(
            f"""
            SELECT *
            FROM experiments
            WHERE id IN ({placeholders})
            ORDER BY id DESC
            """,
            experiment_ids
        ).fetchall()

        return [dict(row) for row in rows]
