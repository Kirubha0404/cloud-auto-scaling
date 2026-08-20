from flask import Flask, render_template, jsonify

from load_balancer import distribute_request, get_servers

from monitoring import get_server_metrics

from scaling_engine import check_scaling

from database import (
    init_database,
    save_server_metrics,
    save_scaling_event,
    get_scaling_history
)


app = Flask(__name__)


# Initialize database
init_database()


@app.route("/")
def home():

    server_data = []

    for server in get_servers():

        metrics = get_server_metrics(server)

        server_info = {

            "id": server["id"],

            "status": server["status"],

            "requests": server["requests"],

            "cpu": metrics["cpu"],

            "memory": metrics["memory"],

            "health": metrics["health"],

            "response_time":
                metrics["response_time"]
        }

        server_data.append(server_info)

    return render_template(
        "dashboard.html",
        servers=server_data
    )


@app.route("/request")
def send_request():

    server = distribute_request()

    metrics = get_server_metrics(server)

    # Save monitoring information
    save_server_metrics(

        server["id"],

        metrics["cpu"],

        metrics["memory"],

        server["requests"],

        metrics["health"],

        metrics["response_time"]
    )

    # Check auto scaling
    scaling_result = check_scaling(
        get_servers()
    )

    # Save scaling event if required
    if scaling_result["action"] != "No Scaling":

        save_scaling_event(

            scaling_result["action"],

            server["id"],

            scaling_result["cpu"],

            scaling_result["message"]
        )

    return jsonify({

        "message":
            "Request processed successfully",

        "server":
            server["id"],

        "requests":
            server["requests"],

        "cpu":
            metrics["cpu"],

        "memory":
            metrics["memory"],

        "health":
            metrics["health"],

        "response_time":
            metrics["response_time"],

        "scaling":
            scaling_result
    })


@app.route("/scale")
def manual_scaling():

    result = check_scaling(
        get_servers()
    )

    if result["action"] != "No Scaling":

        save_scaling_event(

            result["action"],

            "Auto Scaling Engine",

            result["cpu"],

            result["message"]
        )

    return jsonify(result)


@app.route("/history")
def history():

    events = get_scaling_history()

    return render_template(
        "history.html",
        events=events
    )


if __name__ == "__main__":

    app.run(debug=True)