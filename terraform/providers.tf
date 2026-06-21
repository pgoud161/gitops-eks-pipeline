terraform {
  required_version = ">= 1.7.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.50"
    }
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.31"
    }
  }

  # Use an S3 backend in real usage for shared state + locking.
  # Left as local for portfolio/demo purposes — uncomment and fill in for production:
  #
  # backend "s3" {
  #   bucket         = "your-tfstate-bucket"
  #   key            = "gitops-eks-pipeline/terraform.tfstate"
  #   region         = "us-east-1"
  #   dynamodb_table = "terraform-locks"
  #   encrypt        = true
  # }
}

provider "aws" {
  region = var.aws_region
}
