"""Структуровані логи запитів і метрики поточного процесу."""

import json
import logging
from collections import Counter, deque
from datetime import UTC, datetime
from math import ceil
from time import perf_counter
from uuid import uuid4

from fastapi import Request

REQUEST_ID_HEADER = "X-Request-ID"
LATENCY_WINDOW_SIZE = 10_000

_status_codes: Counter[int] = Counter()
_durations_ms: deque[float] = deque(maxlen=LATENCY_WINDOW_SIZE)


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        return json.dumps(
            {
                "ts": datetime.fromtimestamp(record.created, UTC).isoformat(),
                "level": record.levelname.lower(),
                "event": record.getMessage(),
                **record.fields,
            },
            ensure_ascii=False,
        )


logger = logging.getLogger("app.events")
logger.setLevel(logging.INFO)
logger.propagate = False
handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
logger.addHandler(handler)


def log_event(level: int, event: str, **fields: object) -> None:
    logger.log(level, event, extra={"fields": fields})


async def observe_request(request: Request, call_next):
    request_id = uuid4().hex
    request.state.request_id = request_id
    started = perf_counter()
    status = 500
    error = {}
    try:
        response = await call_next(request)
        status = response.status_code
    except Exception as exc:
        error["exception"] = type(exc).__name__
        raise
    finally:
        duration = (perf_counter() - started) * 1000
        _status_codes[status] += 1
        _durations_ms.append(duration)
        if status >= 500:
            level = logging.ERROR
        elif status >= 400:
            level = logging.WARNING
        else:
            level = logging.INFO
        log_event(
            level,
            "request",
            request_id=request_id,
            method=request.method,
            path=request.url.path,
            status=status,
            duration_ms=round(duration, 2),
            **error,
        )

    response.headers[REQUEST_ID_HEADER] = request_id
    return response


async def metrics() -> dict[str, int | float | dict[int, int]]:
    """Повертає завершені запити та p95 останніх вимірювань цього процесу."""
    durations = sorted(_durations_ms)
    p95 = durations[ceil(len(durations) * 0.95) - 1] if durations else 0.0
    return {
        "requests_total": sum(_status_codes.values()),
        "errors_total": sum(count for status, count in _status_codes.items() if status >= 500),
        "status_codes": dict(_status_codes),
        "duration_ms_p95": round(p95, 2),
    }
