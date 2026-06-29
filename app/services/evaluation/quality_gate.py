import json
import sys

from app.services.observability.metrics import get_metrics

# -----------------------------
# Load RAGAS Report
# -----------------------------
with open("data/evaluation/ragas_report.json", "r") as f:
    report = json.load(f)

ragas_metrics = report["metrics"]

faithfulness = float(ragas_metrics["faithfulness"])
answer_relevancy = float(ragas_metrics["answer_relevancy"])

# -----------------------------
# Load Observability Metrics
# -----------------------------
obs = get_metrics()

citation_coverage = obs["citation_coverage"]
failure_rate = obs["failure_rate"]
avg_latency = obs["avg_latency"]

# -----------------------------
# Thresholds
# -----------------------------
MIN_FAITHFULNESS = 0.80
MIN_RELEVANCY = 0.70
MIN_CITATION_COVERAGE = 80
MAX_FAILURE_RATE = 5
MAX_AVG_LATENCY = 10

# -----------------------------
# Report
# -----------------------------
print("\n========== QUALITY GATE ==========\n")

print(f"Faithfulness       : {faithfulness:.2f}")
print(f"Answer Relevancy   : {answer_relevancy:.2f}")
print(f"Citation Coverage  : {citation_coverage:.2f}%")
print(f"Failure Rate       : {failure_rate:.2f}%")
print(f"Average Latency    : {avg_latency:.2f} sec")

print("\n----------------------------------")

# -----------------------------
# Checks
# -----------------------------
if faithfulness < MIN_FAITHFULNESS:
    print("❌ FAILED: Faithfulness below threshold")
    sys.exit(1)

if answer_relevancy < MIN_RELEVANCY:
    print("❌ FAILED: Answer Relevancy below threshold")
    sys.exit(1)

if citation_coverage < MIN_CITATION_COVERAGE:
    print("❌ FAILED: Citation Coverage below threshold")
    sys.exit(1)

if failure_rate > MAX_FAILURE_RATE:
    print("❌ FAILED: Failure Rate above threshold")
    sys.exit(1)

if avg_latency > MAX_AVG_LATENCY:
    print("❌ FAILED: Average Latency above threshold")
    sys.exit(1)

print("\n✅ QUALITY GATE PASSED")