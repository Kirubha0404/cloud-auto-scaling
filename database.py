import sqlite3
from datetime import datetime

DATABASE = "cloud.db"


def get_connection():
    return sqlite3.connect(DATABASE)


def init_database():

    connection = get_connection()
    cursor = connection.cursor()

    # Server monitoring table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS server_metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            server_name TEXT,
            cpu REAL,
            memory REAL,
            requests INTEGER,
            health TEXT,
            response_time REAL,
            created_at TEXT
        )
    """)

    # Scaling history table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scaling_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            action TEXT,
            server_name TEXT,
            cpu REAL,
            message TEXT,
            created_at TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_server_metrics(
    server_name,
    cpu,
    memory,
    requests,
    health,
    response_time
):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO server_metrics
        (
            server_name,
            cpu,
            memory,
            requests,
            health,
            response_time,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        server_name,
        cpu,
        memory,
        requests,
        health,
        response_time,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def save_scaling_event(
    action,
    server_name,
    cpu,
    message
):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO scaling_events
        (
            action,
            server_name,
            cpu,
            message,
            created_at
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        action,
        server_name,
        cpu,
        message,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def get_scaling_history():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            action,
            server_name,
            cpu,
            message,
            created_at
        FROM scaling_events
        ORDER BY id DESC
        LIMIT 20
    """)

    history = cursor.fetchall()

    connection.close()

    return history