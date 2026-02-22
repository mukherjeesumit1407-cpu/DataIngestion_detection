import requests
from config.settings import SLACK_WEBHOOK

def send(msg):

    requests.post(
        SLACK_WEBHOOK,
        json={"text":msg}
    )