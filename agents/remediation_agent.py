from tools.airflow import trigger_dag
from tools.slack import send

def run_remediation(state):

    if state["volume_anomaly"] or state["freshness_lag_days"] > 1:
        trigger_dag("backfill_pipeline")
        send("Auto remediation triggered")

    return state