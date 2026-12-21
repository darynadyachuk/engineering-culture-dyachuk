import logging
import time
import uuid

from fastapi import FastAPI, HTTPException, Request

from app import __version__
from app.config import settings
from app.metrics import metrics
from app.models import Item, ItemCreate, ItemStatus
from app.observability import get_logger
from app.reports import router as reports_router
from app.storage import storage
from app.summary import router as summary_router

logger = get_logger()
app = FastAPI(title=settings.app_name, version=__version__, lifespan=settings.lifespan)

logger.info(
    "service.start",
    extra={
        "event": "service.start",
        "app_name": settings.app_name,
        "app_env": settings.app_env,
    },
)
app.include_router(summary_router)
app.include_router(reports_router)


def _level_for_status(status_code: int) -> int:
    if status_code >= 500:
        return logging.ERROR
    if status_code >= 400:
        return logging.WARNING
    return logging.INFO


@app.middleware("http")
async def log_requests(request: Request, call_next):
    req_id = uuid.uuid4().hex[:8]
    started = time.perf_counter()

    try:
        response = await call_next(request)
    except Exception as exc:
        duration_ms = round((time.perf_counter() - started) * 1000, 2)
        metrics.record(500, duration_ms)
        logger.error(
            "request",
            extra={
                "event": "request",
                "request_id": req_id,
                "method": request.method,
                "path": request.url.path,
                "status": 500,
                "duration_ms": duration_ms,
                "error_type": type(exc).__name__,
                "error": str(exc),
            },
        )
        raise

    duration_ms = round((time.perf_counter() - started) * 1000, 2)
    status_code = response.status_code
    metrics.record(status_code, duration_ms)
    logger.log(
        _level_for_status(status_code),
        "request",
        extra={
            "event": "request",
            "request_id": req_id,
            "method": request.method,
            "path": request.url.path,
            "status": status_code,
            "duration_ms": duration_ms,
        },
    )
    response.headers["X-Request-ID"] = req_id
    return response


@app.get("/health")
def health() -> dict[str, str]:
    """Проста перевірка живості. Потрібна пайплайну і моніторингу."""
    return {"status": "ok", "version": __version__}


@app.get("/metrics")
def get_metrics() -> dict[str, object]:
    """Повертає поточні лічильники запитів, помилок, статусів і p95 затримки."""
    return metrics.snapshot()


@app.get("/items", response_model=list[Item])
def list_items(
    status: ItemStatus | None = None,
    sort: str = "created_at",
) -> list[Item]:
    items = storage.list_all()
    if status is not None:
        items = [item for item in items if item.status == status]
    newest_first = sort.startswith("-")
    field = sort.lstrip("-")
    if field != "created_at":
        raise HTTPException(status_code=422, detail="Сортувати можна лише за created_at")
    return sorted(items, key=lambda item: item.created_at, reverse=newest_first)


@app.post("/items", response_model=Item, status_code=201)
def create_item(payload: ItemCreate) -> Item:
    item = storage.add(payload)
    logger.info(
        "item.created",
        extra={
            "event": "item.created",
            "item_id": item.id,
        },
    )
    return item


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int) -> Item:
    item = storage.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Запис не знайдено")
    return item


@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int) -> None:
    deleted = storage.delete(item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Запис не знайдено")
