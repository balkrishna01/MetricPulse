FROM python:3.9-slim

WORKDIR /app
COPY generate_metrics.py .
RUN pip install influxdb-client prometheus_client

CMD ["python", "generate_metrics.py"]