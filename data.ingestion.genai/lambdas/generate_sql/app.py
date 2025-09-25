import os, json, boto3

bedrock = boto3.client("bedrock-runtime")
MODEL_ID = os.environ.get("MODEL_ID", "anthropic.claude-3-5-sonnet-20240620")

PROMPT_TMPL = """You are a data SQL assistant. Given the Athena table schema and rule, return a single valid Athena SQL (Trino/Presto) with no commentary.

Schema:
fnm_fame_mortgage.payments(
  customerid string, fullname string, fakessn string, employment string,
  fico int, mortgagetotal decimal(18,2), mortgagetermmonths int,
  monthlypayment decimal(12,2), currentpayment decimal(12,2),
  paymentdate date, bank string, partitions: year int, month int)

Business rule:
- Delinquent if CurrentPayment < MonthlyPayment * 0.5 OR missed >= 2 months in last 3 months.

Constraints:
- Use partitions (year, month)
- Select customerid, bank, year, month, delinquent_flag (boolean)
- Filter to Time window: {year}-{month_from}..{year}-{month_to}
Output: ONLY SQL
"""

def handler(event, context):
    year = int(event.get("year", 2025))
    month_from = int(event.get("month_from", 6))
    month_to = int(event.get("month_to", 8))

    prompt = PROMPT_TMPL.format(year=year, month_from=f"{month_from:02d}", month_to=f"{month_to:02d}")
    body = {
        "inputText": prompt,
        "textGenerationConfig": {"maxTokenCount": 1500, "temperature": 0.2}
    }
    resp = bedrock.invoke_model(
        modelId=MODEL_ID,
        accept="application/json",
        contentType="application/json",
        body=json.dumps(body)
    )
    payload = json.loads(resp["body"].read())
    sql = payload.get("outputText","").strip()

    return {"sql": sql, "year": year, "month_from": month_from, "month_to": month_to}
