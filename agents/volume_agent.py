from ml.anomaly_model import detect

def run_volume_check(state):

    dataset = state["dataset"]
    anomaly = detect(dataset)
    state["volume_anomaly"] = anomaly

    return state