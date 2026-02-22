import numpy as np
from tools.redshift import query

def detect(dataset):

    sql = f"""
    select source_count
    from ingestion_audit
    where dataset_name='{dataset}'
    order by src_date desc
    limit 30
    """

    rows = query(sql)

    values = [r[0] for r in rows]

    today = values[0]
    hist = values[1:]

    mean = np.mean(hist)
    std = np.std(hist)

    z = (today - mean)/std

    return abs(z) > 3