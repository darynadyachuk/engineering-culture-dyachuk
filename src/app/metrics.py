import math
import threading


class MetricsStore:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.requests_total = 0
        self.errors_total = 0
        self.status_codes: dict[str, int] = {}
        self.durations_ms: list[float] = []

    def record(self, status_code: int, duration_ms: float) -> None:
        key = str(status_code)
        with self._lock:
            self.requests_total += 1
            if status_code >= 500:
                self.errors_total += 1
            self.status_codes[key] = self.status_codes.get(key, 0) + 1
            self.durations_ms.append(float(duration_ms))

    def snapshot(self) -> dict[str, object]:
        with self._lock:
            total = self.requests_total
            errors = self.errors_total
            codes = dict(sorted(self.status_codes.items()))
            vals = sorted(self.durations_ms)

        if not vals:
            p95 = 0.0
        else:
            idx = max(0, min(len(vals) - 1, math.ceil(0.95 * len(vals)) - 1))
            p95 = round(vals[idx], 2)

        return {
            "requests_total": total,
            "errors_total": errors,
            "status_codes": codes,
            "duration_ms_p95": p95,
        }


metrics = MetricsStore()
