# fnm.terraform.genai

Terraform starter for FNM FAME GenAI data plane: S3, KMS, Glue, Athena WG, EventBridge → SNS, IAM.

## Usage
```bash
cd fnm.terraform.genai
terraform init
terraform plan -var "project_prefix=fnm-fame" -var "region=us-east-1"
terraform apply -auto-approve
```
