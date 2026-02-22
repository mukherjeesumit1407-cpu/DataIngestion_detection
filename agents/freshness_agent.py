from datetime import datetime

def run_freshness_check(state):

    last = state["last_partition"]
    lag = datetime.now().date() - last
    state["freshness_lag_days"] = lag.days

    return state