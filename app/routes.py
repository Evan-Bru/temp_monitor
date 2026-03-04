from flask import render_template, jsonify
from .infra.system_reader import (
    read_afterburner_temps,
    read_ssd_usage
)


def register_routes(app):

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/api/status")
    def system_status():
        cpu_temp, gpu_temp = read_afterburner_temps()
        ssd_usage = read_ssd_usage()

        data = {
            "cpu_temp": cpu_temp,
            "gpu_temp": gpu_temp,
            "ssd_usage": ssd_usage
        }

        return jsonify(data)