#!/bin/bash
echo "Initializing LocalStack resources..."

# Create S3 Buckets
awslocal s3 mb s3://raw-claims-bucket
awslocal s3 mb s3://processed-claims-bucket

# Create SQS Queue
awslocal sqs create-queue --queue-name claims-review-queue

# Create SNS Topic
awslocal sns create-topic --name claims-alert-topic

echo "LocalStack resources initialized!"