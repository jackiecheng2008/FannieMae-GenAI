provider "aws" {
  region = var.region
}

locals {
  name_prefix = "${var.project_prefix}-genai"
  tags = {
    Project   = var.project_prefix
    Component = "infra"
    Owner     = var.owner
    ManagedBy = "terraform"
  }
}
