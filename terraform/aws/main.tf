terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

# Least-privilege read-only IAM policy for FinOps scanning ($0.00/month)
resource "aws_iam_policy" "finops_readonly_policy" {
  name        = "MultiCloudFinOpsScannerPolicy"
  description = "Read-only EC2 volume and Elastic IP permissions for FinOps Bot"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "ec2:DescribeVolumes",
          "ec2:DescribeAddresses",
          "ce:GetCostAndUsage"
        ]
        Resource = "*"
      }
    ]
  })

  tags = {
    Project     = "MultiCloud-FinOps-Drift-Bot"
    ManagedBy   = "Terraform"
    Environment = "Production"
  }
}

output "finops_policy_arn" {
  value = aws_iam_policy.finops_readonly_policy.arn
}
