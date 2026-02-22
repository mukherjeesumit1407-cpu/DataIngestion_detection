from tools.redshift import query

def run_partition_check(state):

    dataset = state["dataset"]

    sql = f"""
    select max(src_date)
    from ingestion_audit
    where dataset_name='{dataset}'
    """

    result = query(sql)

    state["last_partition"] = result[0][0]

    return state