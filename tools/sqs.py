import boto3
import json
from config.settings import QUEUE_URL

sqs = boto3.client("sqs")

def poll():

    r = sqs.receive_message(
        QueueUrl=QUEUE_URL,
        MaxNumberOfMessages=5
    )

    msgs = r.get("Messages",[])
    jobs = []

    for m in msgs:
        jobs.append(json.loads(m["Body"]))

    return jobs