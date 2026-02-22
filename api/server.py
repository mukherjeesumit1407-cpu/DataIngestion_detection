from fastapi import FastAPI
from workflows.langgraph_pipeline import graph

app = FastAPI()

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/run")

def run(job: dict):
    result = graph.invoke(job)
    return result