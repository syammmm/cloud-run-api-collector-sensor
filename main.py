from flask import Flask, request, jsonify
from google.cloud import monitoring_v3
import time, os
from google.protobuf.timestamp_pb2 import Timestamp
import logging

app = Flask(__name__)
client = monitoring_v3.MetricServiceClient()
PROJECT_ID = os.environ["PROJECT_ID"]
PROJECT_NAME = f"projects/{PROJECT_ID}"

def push_metric(metric_type, value, epoch_ts: int):
    series = monitoring_v3.TimeSeries()
    series.metric.type = metric_type
    series.resource.type = "global"

    # buat point secara eksplisit
    point = monitoring_v3.Point()
    point.value.double_value = float(value)

    ts = Timestamp()
    # ts.seconds = int(time.time())
    ts.seconds = int(epoch_ts) 
    point.interval.end_time = ts

    # APPEND (bukan add)
    series.points.append(point)

    client.create_time_series(
        name=PROJECT_NAME,
        time_series=[series]
    )

@app.route("/ingest", methods=["POST"])
def ingest():
    data = request.json

    temperature = data.get("temperature")
    moisture = data.get("moisture")
    timestamp = data.get("timestamp")  # epoch dari ESP32

    logging.info({
        "temperature": temperature,
        "moisture": moisture,
        "timestamp": timestamp
    })

    try:
        if timestamp is None:
            return {"error": "timestamp required"}, 400
        
        if temperature is not None:
            push_metric(
                "custom.googleapis.com/soil/temperature_celsius",
                temperature, timestamp
            )

        if moisture is not None:
            push_metric(
                "custom.googleapis.com/soil/moisture_percent",
                moisture,
                timestamp
            )

    except Exception as e:
        logging.exception("Failed to push metric")
        return jsonify({"status": "error", "detail": str(e)}), 500

    return jsonify({"status": "ok"})