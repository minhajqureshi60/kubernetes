from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics
import os

app = Flask(__name__)
metrics = PrometheusMetrics(app)

@app.route("/")
def home():
    return f"Hello from EKS! Running on pod: {os.environ.get('HOSTNAME')}\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
