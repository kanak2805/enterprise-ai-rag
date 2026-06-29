import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(ROOT))

import sqlite3
import streamlit as st

from app.services.observability.metrics import get_metrics

st.set_page_config(
    page_title="Observability Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 RAG Observability Dashboard")

# -----------------------------
# Summary Metrics
# -----------------------------
metrics = get_metrics()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Requests", metrics["requests"])
    st.metric("Average Cost", f"${metrics['avg_cost']:.6f}")

with col2:
    st.metric("Average Latency", f"{metrics['avg_latency']} sec")
    st.metric("P50 Latency", f"{metrics['p50_latency']} sec")

with col3:
    st.metric("P95 Latency", f"{metrics['p95_latency']} sec")
    st.metric("Failure Rate", f"{metrics['failure_rate']} %")

st.metric(
    "Citation Coverage",
    f"{metrics['citation_coverage']} %"
)

st.divider()

# -----------------------------
# Recent Requests
# -----------------------------
st.subheader("Recent Requests")

conn = sqlite3.connect("rag.db")

query = """
SELECT
    created_at,
    question,
    latency,
    cost,
    num_citations,
    success
FROM query_logs
ORDER BY id DESC
LIMIT 20
"""

rows = conn.execute(query).fetchall()
conn.close()

if rows:
    st.dataframe(
        rows,
        use_container_width=True
    )
else:
    st.info("No requests logged yet.")

st.divider()

# -----------------------------
# Latency Trend
# -----------------------------
st.subheader("Latency Trend")

conn = sqlite3.connect("rag.db")

latency_df = conn.execute("""
SELECT
    created_at,
    latency
FROM query_logs
ORDER BY created_at
""").fetchall()

conn.close()

if latency_df:

    import pandas as pd

    df = pd.DataFrame(
        latency_df,
        columns=[
            "Time",
            "Latency"
        ]
    )

    st.line_chart(
        df.set_index("Time")
    )

else:
    st.info("No latency data available.")