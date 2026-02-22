from tools.sqs import poll
from agents.orchestrator import process_job
import time


def worker():

    while True:
        jobs = poll()
        for job in jobs:
            process_job(job)

        time.sleep(5)

if __name__ == "__main__":
    worker()