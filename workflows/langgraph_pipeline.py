from langgraph.graph import StateGraph
from agents.partition_agent import run_partition_check
from agents.freshness_agent import run_freshness_check
from agents.volume_agent import run_volume_check
from agents.rca_agent import run_rca
from agents.reasoning_agent import run_reasoning
from agents.remediation_agent import run_remediation

class State(dict):
    pass

builder = StateGraph(State)

builder.add_node("partition", run_partition_check)
builder.add_node("freshness", run_freshness_check)
builder.add_node("volume", run_volume_check)
builder.add_node("rca", run_rca)
builder.add_node("reasoning", run_reasoning)
builder.add_node("remediation", run_remediation)

builder.set_entry_point("partition")

builder.add_edge("partition","freshness")
builder.add_edge("freshness","volume")
builder.add_edge("volume","rca")
builder.add_edge("rca","reasoning")
builder.add_edge("reasoning","remediation")

graph = builder.compile()