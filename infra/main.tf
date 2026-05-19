provider "aws" {
  region                      = "us-east-1"
  access_key                  = "test"
  secret_key                  = "test"
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  s3_use_path_style           = true

  endpoints {
    s3  = "http://localhost:4566"
    sqs = "http://localhost:4566"
    sns = "http://localhost:4566"
  }
}

resource "aws_s3_bucket" "raw_data" {
  bucket = "raw-claims-bucket"
}

resource "aws_sqs_queue" "claims_queue" {
  name = "claims-review-queue"
}

resource "aws_sns_topic" "claims_alert" {
  name = "claims-alert-topic"
}