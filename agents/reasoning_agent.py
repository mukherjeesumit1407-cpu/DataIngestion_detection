from llm.llm_client import ask
from llm.prompts import RCA_PROMPT

def run_reasoning(state):

    rca = state["rca"]
    explanation = ask(RCA_PROMPT.format(context=rca))
    state["llm_explanation"] = explanation

    return state