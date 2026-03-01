from fastapi import FastAPI
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI()

REQ = Counter("http_requests_total", "Total HTTP requests", ["path"])

@app.get("/healthz")
def healthz():
    REQ.labels(path="/healthz").inc()
    return {"ok": True}

@app.get("/api")
def api():
    REQ.labels(path="/api").inc()
    return {"service": "demo-api", "version": "v1"}

@app.get("/metrics")
def metrics():
    data = generate_latest()
    return data, 200, {"Content-Type": CONTENT_TYPE_LATEST}
