variable "region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "project_prefix" {
  description = "Resource name prefix"
  type        = string
  default     = "fnm-fame"
}

variable "owner" {
  description = "Tag: Owner"
  type        = string
  default     = "data-platform"
}

variable "bucket_name" {
  description = "Primary data bucket name"
  type        = string
  default     = "fnm-fame-mortgage-data"
}

variable "alert_email" {
  description = "Optional email subscription for SNS topic"
  type        = string
  default     = null
}
