import time
import traceback
from typing import Dict, Any
from workflows.langgraph_pipeline import graph
from observability.metrics import jobs, latency
from observability.tracing import tracer
from tools.slack import send

REQUIRED_FIELDS = ["dataset"]

def validate_job(job: Dict[str, Any]) -> None:
    """
    Ensures incoming SQS job has required fields.
    """

    missing = [f for f in REQUIRED_FIELDS if f not in job]
    if missing:
        raise ValueError(f"Missing fields: {missing}")

def enrich_job(job: Dict[str, Any]) -> Dict[str, Any]:
    """
    Add metadata useful for agents.
    """

    job["received_at"] = int(time.time())
    job.setdefault("priority", "normal")
    job.setdefault("retry_count", 0)

    return job


def execute_graph(job: Dict[str, Any]) -> Dict[str, Any]:
    """
    Executes the LangGraph workflow.
    """

    result = graph.invoke(job)
    return result


def process_job(job: Dict[str, Any]) -> Dict[str, Any]:
    """
    Main orchestration entrypoint.
    """

    with tracer.start_as_current_span("process_job"):

        start = time.time()

        try:
            validate_job(job)
            job = enrich_job(job)
            result = execute_graph(job)
            jobs.inc()
            latency.observe(time.time() - start)
            return result

        except Exception as e:
            error = traceback.format_exc()
            send(f"""AI Monitor Failure - Dataset: {job.get("dataset")} - Error: {str(e)}{error}"""
            )

            raise


def retry_job(job: Dict[str, Any]) -> None:
    """
    Handles retry logic before escalation.
    """

    retry = job.get("retry_count", 0)
    if retry < 3:
        job["retry_count"] = retry + 1
        process_job(job)
    else:
        escalate(job)


def escalate(job: Dict[str, Any]) -> None:
    """
    Final escalation after retries exhausted.
    """

    send(
        f"""
CRITICAL DATA PIPELINE FAILURE

Dataset: {job.get("dataset")}
Retries Exhausted
Manual intervention required.
"""
    )