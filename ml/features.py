def build_features(rows):

    return {
        "mean": sum(rows)/len(rows),
        "max": max(rows),
        "min": min(rows)
    }