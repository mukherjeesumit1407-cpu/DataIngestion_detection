from prometheus_client import Counter, Histogram

jobs = Counter(
    "jobs_processed",
    "Jobs processed"
)

latency = Histogram(
    "agent_latency_seconds",
    "Agent runtime"
)