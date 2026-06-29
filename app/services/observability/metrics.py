import sqlite3
import statistics

DB_PATH = "rag.db"


def get_metrics():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            latency,
            cost,
            has_citation,
            success
        FROM query_logs
    """)

    rows = cursor.fetchall()
    conn.close()

    if not rows:
        return {
            "requests": 0,
            "avg_latency": 0,
            "p50_latency": 0,
            "p95_latency": 0,
            "avg_cost": 0,
            "citation_coverage": 0,
            "failure_rate": 0,
        }

    latencies = [row["latency"] for row in rows]
    costs = [row["cost"] for row in rows]

    requests = len(rows)

    avg_latency = statistics.mean(latencies)
    p50_latency = statistics.median(latencies)

    latencies = sorted(latencies)
    p95_index = int(0.95 * (requests - 1))
    p95_latency = latencies[p95_index]

    avg_cost = statistics.mean(costs)

    citation_coverage = (
        sum(row["has_citation"] for row in rows)
        / requests
    ) * 100

    failure_rate = (
        sum(1 for row in rows if row["success"] == 0)
        / requests
    ) * 100

    return {
        "requests": requests,
        "avg_latency": round(avg_latency, 2),
        "p50_latency": round(p50_latency, 2),
        "p95_latency": round(p95_latency, 2),
        "avg_cost": round(avg_cost, 6),
        "citation_coverage": round(citation_coverage, 2),
        "failure_rate": round(failure_rate, 2),
    }