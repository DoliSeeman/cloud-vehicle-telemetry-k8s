import random
import psutil
from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Vehicle & Cloud Telemetry</title></head>
<body style="font-family: Arial; text-align: center; margin-top: 50px;">
    <h2>Cloud Infrastructure & Vehicle Telemetry Monitor</h2>
    <p><b>CPU Utilization:</b> {{ cpu }}% | <b>Memory Utilization:</b> {{ mem }}%</p>
    <p style="color: red;"><b>{{ message }}</b></p>
    <p>View live vehicle telemetry JSON at <a href="/telemetry">/telemetry</a></p>
</body>
</html>
"""

@app.route("/")
def index():
    cpu_metric = psutil.cpu_percent()
    mem_metric = psutil.virtual_memory().percent
    msg = "High CPU or Memory Detected — Scale Up!" if (cpu_metric > 80 or mem_metric > 80) else "Cluster Healthy"
    return render_template_string(HTML_TEMPLATE, cpu=cpu_metric, mem=mem_metric, message=msg)

@app.route("/telemetry")
def telemetry():
    return {
        "vehicle_speed_kmh": random.randint(40, 110),
        "battery_soc_percent": round(random.uniform(65.0, 98.5), 1),
        "motor_temp_c": random.randint(45, 82)
    }

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
