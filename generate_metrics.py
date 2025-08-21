import os
import time
import random
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
from prometheus_client import start_http_server, Gauge

# InfluxDB configuration from environment variables
url = os.getenv("INFLUXDB_URL", "http://influxdb:8086")
token = os.getenv("INFLUXDB_TOKEN")
org = os.getenv("INFLUXDB_ORG")
bucket = os.getenv("INFLUXDB_BUCKET")

# Initialize InfluxDB client
client = InfluxDBClient(url=url, token=token, org=org)
write_api = client.write_api(write_option=SYNCHRONOUS)

# Prometheus metrics
cpu_usage_gauge = Gauge('cpu_usage', 'CPU usage percentage', ['host'])
memory_usage_gauge = Gauge('memory_usage', 'Memory usage in MB', ['host'])



def generate_metrics():
    # Start Prometheus metrics server
    start_http_server(8000)
    print("Prometheus metrics server started on port 8000")

    while True:
        # Generate sample metrics
        cpu_usage = random.uniform(10, 90)
        memory_usage = random.uniform(100, 1000)

        # Update Prometheus metrics
        cpu_usage_gauge.labels(host="demo-server").set(cpu_usage)
        memory_usage_gauge.labels(host="demo-server").set(memory_usage)

        # Write to InfluxDB
        point = (
            Point("system_metrics")
            .tag("host", "demo-server")
            .field("cpu_usage", cpu_usage)
            .field("memory_usage", memory_usage)
        )
        write_api.write(bucket=bucket, record=point)
        print(f"Written: cpu_usage={cpu_usage}, memory_usage={memory_usage}")

        time.sleep(5)  # Generate metrics every 5 seconds


if __name__ == "__main__":
    try:
        generate_metrics()
    except KeyboardInterrupt:
        print("Stopping metric generation")
        client.close()
        # server.server_close()