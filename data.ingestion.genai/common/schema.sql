CREATE DATABASE IF NOT EXISTS fnm_fame_mortgage;

CREATE EXTERNAL TABLE IF NOT EXISTS fnm_fame_mortgage.payments (
  customerid string,
  fullname string,
  fakessn string,
  employment string,
  fico int,
  mortgagetotal decimal(18,2),
  mortgagetermmonths int,
  monthlypayment decimal(12,2),
  currentpayment decimal(12,2),
  paymentdate date,
  bank string
)
PARTITIONED BY (year int, month int)
STORED AS PARQUET
LOCATION 's3://fnm-fame-mortgage-data/curated/payments/';

MSCK REPAIR TABLE fnm_fame_mortgage.payments;
