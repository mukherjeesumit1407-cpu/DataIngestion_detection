from tools.s3 import list_files

def run_rca(state):

    dataset = state["dataset"]
    files = list_files(dataset)

    if len(files) == 0:
        state["rca"] = "No upstream files"
    else:
        state["rca"] = "Pipeline execution failure"

    return state