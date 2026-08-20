# scaling_engine.py

MIN_SERVERS = 2
MAX_SERVERS = 5

SCALE_UP_THRESHOLD = 70
SCALE_DOWN_THRESHOLD = 30


def calculate_average_cpu(servers):

    if not servers:
        return 0

    total_cpu = 0

    for server in servers:
        total_cpu += server.get("cpu", 0)

    return total_cpu / len(servers)


def scale_up(servers):

    if len(servers) >= MAX_SERVERS:
        return "Maximum server limit reached"

    new_server_number = len(servers) + 1

    new_server = {
        "id": f"Server {new_server_number}",
        "status": "Active",
        "requests": 0
    }

    servers.append(new_server)

    return f"{new_server['id']} added successfully"


def scale_down(servers):

    if len(servers) <= MIN_SERVERS:
        return "Minimum server limit reached"

    removed_server = servers.pop()

    return f"{removed_server['id']} removed successfully"


def check_scaling(servers):

    average_cpu = calculate_average_cpu(servers)

    if average_cpu > SCALE_UP_THRESHOLD:

        message = scale_up(servers)

        return {
            "action": "Scale Up",
            "cpu": round(average_cpu, 2),
            "message": message
        }

    elif average_cpu < SCALE_DOWN_THRESHOLD:

        message = scale_down(servers)

        return {
            "action": "Scale Down",
            "cpu": round(average_cpu, 2),
            "message": message
        }

    else:

        return {
            "action": "No Scaling",
            "cpu": round(average_cpu, 2),
            "message": "System operating normally"
        }