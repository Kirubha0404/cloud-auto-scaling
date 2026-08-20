# load_balancer.py

servers = [
    {
        "id": "Server 1",
        "status": "Active",
        "requests": 0
    },

    {
        "id": "Server 2",
        "status": "Active",
        "requests": 0
    }
]

current_server = 0


def distribute_request():

    global current_server

    if not servers:
        return None

    current_server = current_server % len(servers)

    server = servers[current_server]

    current_server = (
        current_server + 1
    ) % len(servers)

    server["requests"] += 1

    return server


def get_servers():

    return servers