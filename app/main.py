from fastapi import FastAPI

from app.api.routes import router
from app.database import init_db

from app.services.observability.latency import latency_tracker
from app.services.observability.cost_tracker import cost_tracker
from app.services.observability.citation_tracker import citation_tracker
from app.services.observability.metrics import get_metrics


app = FastAPI(
    title="Enterprise AI Assistant"
)

# Initialize database once when FastAPI starts
@app.on_event("startup")
def startup():
    init_db()

# Register API routes
app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Enterprise AI RAG Running"
    }


@app.get("/metrics/latency")
def latency_metrics():
    """Returns latency statistics."""
    return latency_tracker.get_metrics()


@app.get("/metrics/cost")
def cost_metrics():
    """Returns request cost statistics."""
    return cost_tracker.get_metrics()


@app.get("/metrics/citations")
def citation_metrics():
    """Returns citation coverage statistics."""
    return citation_tracker.get_metrics()


@app.get("/metrics/summary")
def metrics_summary():
    """Returns overall observability metrics."""
    return get_metrics()