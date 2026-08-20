# monitoring.py

import random
import time


def get_server_metrics(server):
    """
    Generate monitoring information for a simulated server.
    """

    requests = server["requests"]

    # Simulated CPU usage
    cpu_usage = min(100, 20 + (requests * 5) + random.randint(0, 10))

    # Simulated memory usage
    memory_usage = min(100, 25 + (requests * 3) + random.randint(0, 8))

    # Simulated response time
    response_time = round(random.uniform(0.1, 1.5), 2)

    # Server health
    if cpu_usage >= 90 or memory_usage >= 90:
        health = "Critical"
    elif cpu_usage >= 75 or memory_usage >= 75:
        health = "Warning"
    else:
        health = "Healthy"

    return {
        "cpu": cpu_usage,
        "memory": memory_usage,
        "requests": requests,
        "health": health,
        "response_time": response_time
    }