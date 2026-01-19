from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest
import time
import random

app = Flask(__name__)

# Metric: count number of requests
REQUEST_COUNT = Counter(
    'http_requests_total',
    'Total number of HTTP requests'
)

# Metric: request response time
REQUEST_LATENCY = Histogram(
    'http_request_duration_seconds',
    'HTTP request latency'
)

@app.route("/")
def home():
    REQUEST_COUNT.inc()
    return jsonify({"message": "Hello from simple API"})

@app.route("/slow")
@REQUEST_LATENCY.time()
def slow_api():
    REQUEST_COUNT.inc()
    time.sleep(random.uniform(0.5, 2.0))
    return jsonify({"message": "Slow API response"})

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {'Content-Type': 'text/plain'}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)