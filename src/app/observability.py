import json
import logging
from datetime import datetime, timezone
from typing import Any

FIELDS = (
    "request_id",
    "method",
    "path",
    "status",
    "duration_ms",
    "item_id",
    "app_name",
    "app_env",
    "error",
    "error_type",
)


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        row: dict[str, Any] = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname.lower(),
            "event": getattr(record, "event", record.getMessage()),
        }
        for name in FIELDS:
            val = getattr(record, name, None)
            if val is not None:
                row[name] = val
        return json.dumps(row, ensure_ascii=False)


def get_logger() -> logging.Logger:
    log = logging.getLogger("app")
    log.setLevel(logging.INFO)
    log.propagate = False
    if not log.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(JsonFormatter())
        log.addHandler(handler)
    return log
