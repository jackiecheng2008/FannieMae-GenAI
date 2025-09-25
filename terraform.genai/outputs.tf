output "bucket_name" {
  value = aws_s3_bucket.data.bucket
}

output "kms_key_arn"  {
  value = aws_kms_key.data.arn
}

output "glue_db"      {
  value = aws_glue_catalog_database.db.name
}

output "athena_wg"    {
  value = aws_athena_workgroup.wg.name
}

output "sns_topic_arn"{
  value = aws_sns_topic.delinquency.arn
}
