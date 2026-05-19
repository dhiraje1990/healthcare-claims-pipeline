import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, current_timestamp
import boto3
import json

# Configuration - NOTE: 'localstack' is the hostname inside the docker network
S3_ENDPOINT_URL = "http://localstack:4566"
SQS_ENDPOINT_URL = "http://localstack:4566"
RAW_PATH = "s3a://raw-claims-bucket/*.json"
PROCESSED_PATH = "s3a://processed-claims-bucket/cleaned_claims/"
QUEUE_URL = "http://localstack:4566/000000000000/claims-review-queue"

def main():
    # Force Spark to use LocalStack and dummy credentials
    spark = SparkSession.builder \
        .appName("HealthcareClaimsProcessing") \
        .config("spark.hadoop.fs.s3a.endpoint", S3_ENDPOINT_URL) \
        .config("spark.hadoop.fs.s3a.access.key", "test") \
        .config("spark.hadoop.fs.s3a.secret.key", "test") \
        .config("spark.hadoop.fs.s3a.path.style.access", "true") \
        .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem") \
        .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false") \
        .config("fs.s3a.aws.credentials.provider", "org.apache.hadoop.fs.s3a.SimpleAWSCredentialsProvider") \
        .getOrCreate()

    print("Reading data from S3...")
    
    try:
        df = spark.read.json(RAW_PATH)
        
        # Check if DataFrame is empty
        if df.count() == 0:
            print("No data found in S3. Check if the generator ran successfully.")
            return

        print(f"Read {df.count()} records. Transforming...")

        # Data Transformation
        processed_df = df.withColumn("claim_amount", col("claim_amount").cast("double")) \
                         .withColumn("processed_at", current_timestamp()) \
                         .withColumn("is_high_value", when(col("claim_amount") > 50000, True).otherwise(False))

        print(f"Writing processed data to {PROCESSED_PATH}...")
        processed_df.write.mode("overwrite").parquet(PROCESSED_PATH)

        # Identify High-Value Claims and notify via SQS
        high_value_claims = processed_df.filter(col("is_high_value") == True).collect()
        
        print(f"Found {len(high_value_claims)} high-value claims. Sending to SQS...")
        
        # SQS Client needs to know it's hitting LocalStack too
        sqs = boto3.client('sqs', 
                           endpoint_url=SQS_ENDPOINT_URL, 
                           region_name='us-east-1',
                           aws_access_key_id="test",
                           aws_secret_access_key="test")
        
        for row in high_value_claims:
            message_payload = {
                "claim_id": row["claim_id"],
                "amount": row["claim_amount"],
                "patient_id": row["patient_id"],
                "reason": "HIGH_VALUE_CLAIM"
            }
            
            sqs.send_message(
                QueueUrl=QUEUE_URL,
                MessageBody=json.dumps(message_payload)
            )

        print("PySpark Job Completed Successfully!")
        
    except Exception as e:
        print(f"Error during processing: {e}")
    finally:
        spark.stop()

if __name__ == "__main__":
    main()