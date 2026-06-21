from fastapi import FastAPI, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
import os
import socket

app = FastAPI(title="GitOps Demo Service")

REQUEST_COUNT = Counter(
    "app_requests_total", "Total number of requests received", ["endpoint"]
)


@app.get("/")
def root():
    REQUEST_COUNT.labels(endpoint="/").inc()
    return {
        "message": "Hello from the GitOps demo service",
        "hostname": socket.gethostname(),
        "version": os.getenv("APP_VERSION", "dev"),
    }


@app.get("/health")
def health():
    """Used by the Kubernetes liveness/readiness probes."""
    REQUEST_COUNT.labels(endpoint="/health").inc()
    return {"status": "healthy"}


@app.get("/metrics")
def metrics():
    """Prometheus scrape endpoint."""
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)
