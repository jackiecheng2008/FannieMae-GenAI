import os, json, time, boto3

athena  = boto3.client("athena")
s3 = boto3.client("s3")

ATHENA_DB = os.environ.get("ATHENA_DATABASE", "fnm_fame_mortgage")
ATHENA_WG = os.environ.get("ATHENA_WORKGROUP", os.getenv("ATHENA_WG", "primary"))
RESULTS_S3 = os.environ.get("RESULTS_S3", "s3://fnm-fame-mortgage-data/results/athena/")

def wait_for_query(qid, sleep=2.0, timeout=120):
    start = time.time()
    while True:
        r = athena.get_query_execution(QueryExecutionId=qid)
        s = r["QueryExecution"]["Status"]["State"]
        if s in ("SUCCEEDED","FAILED","CANCELLED"):
            return s
        if time.time() - start > timeout:
            raise TimeoutError(f"Athena query timed out {qid}")
        time.sleep(sleep)

def handler(event, context):
    sql = event.get("sql")
    if not sql:
        raise ValueError("Missing 'sql' in event")

    resp = athena.start_query_execution(
        QueryString=sql,
        QueryExecutionContext={"Database": ATHENA_DB},
        WorkGroup=ATHENA_WG,
        ResultConfiguration={"OutputLocation": RESULTS_S3}
    )
    qid = resp["QueryExecutionId"]
    state = wait_for_query(qid)
    return {"queryExecutionId": qid, "state": state, "results_s3": RESULTS_S3}
