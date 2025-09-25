#!/usr/bin/env python3
"""
Generate synthetic mortgage payment parquet data for 100 accounts across 2024 (Jan-Dec)
and 2025 (Jan-Aug). Upload to S3 under raw/{bank}/year=YYYY/month=MM/.
"""
import os, uuid, random, datetime as dt
import numpy as np
import pandas as pd
import boto3
import pyarrow as pa
import pyarrow.parquet as pq
from faker import Faker

BUCKET = os.getenv("BUCKET_NAME", "fnm-fame-mortgage-data")
KMS_ALIAS_OR_ARN = os.getenv("KMS_KEY_ID", "alias/fnm-fame-datalake")
BANKS = ["CapitalOne","BankOfAmerica","WellsFargo"]
N_ACCOUNTS = int(os.getenv("N_ACCOUNTS", "100"))

fake = Faker()
s3 = boto3.client("s3")

def make_accounts(n):
    rows=[]
    for _ in range(n):
        cid = str(uuid.uuid4())[:8]
        name = fake.name()
        ssn  = fake.ssn()
        emp  = random.choice(["FT","PT","Contract","Self-Employed"])
        fico = random.randint(560,820)
        total= round(random.uniform(120_000,1_200_000),2)
        term = random.choice([180,240,300,360])
        mpay = round(total/term*random.uniform(1.002,1.015),2)
        rows.append([cid,name,ssn,emp,fico,total,term,mpay])
    return pd.DataFrame(rows, columns=[
        "CustomerID","FullName","FakeSSN","Employment","FICO","MortgageTotal","MortgageTermMonths","MonthlyPayment"
    ])

def gen_months(year, m_from=1, m_to=12):
    for m in range(m_from, m_to+1):
        yield year, m, dt.date(year,m,1)

def synth_year(year, months):
    base = make_accounts(N_ACCOUNTS)
    out = []
    for bank in BANKS:
        for y,m,d in gen_months(year, 1, months):
            df = base.copy()
            df["Bank"] = bank
            df["PaymentDate"] = pd.to_datetime(d) + pd.to_timedelta(np.random.randint(0,10,len(df)),unit="D")
            drift = np.random.normal(0,0.05,len(df))  # +/- 5%
            severe = np.random.rand(len(df)) < 0.12   # 12% severe underpay/miss
            df["CurrentPayment"] = np.where(
                severe,
                df["MonthlyPayment"] * (0.0 + np.maximum(0,1+drift)),
                df["MonthlyPayment"] * (1 + np.maximum(-0.02, drift))
            )
            out.append(df)
    return pd.concat(out, ignore_index=True)

def write_parquet_and_upload(df: pd.DataFrame, year: int):
    table = pa.Table.from_pandas(df)
    local_path = f"payments_{year}.parquet"
    pq.write_table(table, local_path, compression="snappy")

    for bank in BANKS:
        for m in sorted(df.loc[df.Bank==bank, "PaymentDate"].dt.month.unique()):
            key = f"raw/{bank}/year={year}/month={m:02d}/payments.parquet"
            s3.upload_file(local_path, BUCKET, key,
                ExtraArgs={"ServerSideEncryption":"aws:kms","SSEKMSKeyId":KMS_ALIAS_OR_ARN})
            print(f"Uploaded s3://{BUCKET}/{key}")

def main():
    # 2024 full year
    df2024 = synth_year(2024, 12)
    write_parquet_and_upload(df2024, 2024)

    # 2025 Jan-Aug
    df2025 = synth_year(2025, 8)
    write_parquet_and_upload(df2025, 2025)

if __name__ == "__main__":
    main()
