import os, json, boto3

events = boto3.client("events")

def handler(event, context):
    """
    Event is expected to contain a list of delinquent records or a single dict.
    Example:
    {"records": [{"customerid":"abc","bank":"CapitalOne","year":2025,"month":7}]}
    """
    recs = event.get("records", [])
    if isinstance(event, dict) and recs == []:
        # maybe a single record
        keys = {"customerid","bank","year","month"}
        if keys.issubset(set(event.keys())):
            recs = [event]

    entries = [{
        "Source": "fame.delinquency",
        "DetailType": "DelinquencyDetected",
        "Detail": json.dumps(r)
    } for r in recs]

    if not entries:
        return {"status":"no-op","reason":"no records"}

    resp = events.put_events(Entries=entries[:10])  # batch up to 10
    return {"status":"ok","failed": resp.get("FailedEntryCount"), "entries": len(entries)}
