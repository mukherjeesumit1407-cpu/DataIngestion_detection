import requests
from config.settings import AIRFLOW_API

def trigger_dag(dag):

    requests.post(
        f"{AIRFLOW_API}/api/v1/dags/{dag}/dagRuns",
        json={}
    )