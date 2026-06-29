from time import perf_counter
import numpy as np


class LatencyTracker:
    """Tracks request latencies and computes latency metrics."""

    def __init__(self):
        self.latencies = []

    def start(self):
        """Start timer."""
        return perf_counter()

    def stop(self, start_time):
        """Stop timer and return elapsed time."""
        return perf_counter() - start_time

    def record(self, latency_seconds: float):
        """Record request latency."""
        self.latencies.append(latency_seconds)

    def get_metrics(self):
        """Return latency statistics."""
        if not self.latencies:
            return {
                "requests": 0,
                "average": 0,
                "p50": 0,
                "p95": 0,
                "p99": 0,
            }

        return {
            "requests": len(self.latencies),
            "average": round(float(np.mean(self.latencies)), 3),
            "p50": round(float(np.percentile(self.latencies, 50)), 3),
            "p95": round(float(np.percentile(self.latencies, 95)), 3),
            "p99": round(float(np.percentile(self.latencies, 99)), 3),
        }


# Singleton instance used across the application
latency_tracker = LatencyTracker()