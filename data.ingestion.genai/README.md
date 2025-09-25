# data.ingestion.genai

Source bundle for the FNM FAME GenAI mortgage delinquency project.

## Structure
```
src/data.ingestion.genai/
├─ generators/
│  └─ generate_payments.py
├─ glue_jobs/
│  ├─ curate_payments_job.py
│  ├─ requirements.txt
│  └─ Dockerfile                   # Local test image for Glue job
├─ lambdas/
│  ├─ generate_sql/app.py
│  ├─ run_athena/app.py
│  └─ publish_delinquency_event/app.py
├─ state_machines/
│  └─ delinquency_chain.asl.json   # Step Functions ASL
├─ common/
│  └─ schema.sql
├─ events/
│  ├─ generate_sql_event.json
│  ├─ run_athena_event.json
│  └─ sample_delinquency_detail.json
├─ Makefile                        # Zip lambdas for deployment
└─ requirements.txt                # local-only deps for generators
```

## Lambda Packaging (Makefile)
```bash
# Zip all lambdas under ./dist/
make zip-lambdas

# Zip one lambda
make zip-generate-sql
make zip-run-athena
make zip-publish-event

# Cleanup dist/ artifacts
make clean
```

## Step Functions (ASL JSON)
See `state_machines/delinquency_chain.asl.json`. Minimal input:
```json
{
  "generate_sql_lambda_arn": "arn:aws:lambda:us-east-1:111122223333:function:generate-sql",
  "run_athena_lambda_arn": "arn:aws:lambda:us-east-1:111122223333:function:run-athena",
  "publish_event_lambda_arn": "arn:aws:lambda:us-east-1:111122223333:function:publish-delinquency-event",
  "generate_params": {"year": 2025, "month_from": 6, "month_to": 8},
  "publish_payload": {
    "records": [
      {"customerid": "1234abcd", "bank": "CapitalOne", "year": 2025, "month": 7, "delinquent_flag": true}
    ]
  }
}
```
Create the state machine:
```bash
aws stepfunctions create-state-machine   --name fnm-fame-delinquency-chain   --definition file://state_machines/delinquency_chain.asl.json   --role-arn arn:aws:iam::111122223333:role/stepfunctions-exec-role
```

## Local Glue Job Testing (Docker)
Build the image and run the job locally with Glue libs:
```bash
# Build
docker build -t glue-local:4.0 ./glue_jobs

# Example run (you can mount AWS creds and test S3 access with localstack/minio as needed)
docker run --rm -it   -v $(pwd):/app   glue-local:4.0   spark-submit /app/glue_jobs/curate_payments_job.py     --raw_prefix s3://fnm-fame-mortgage-data/raw/     --curated_prefix s3://fnm-fame-mortgage-data/curated/payments/
```
If testing against real S3, export your AWS credentials in the container or mount `~/.aws`.
