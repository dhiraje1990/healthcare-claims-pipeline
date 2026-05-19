import boto3
import json
import time
import os

# Configuration from Environment Variables (set in docker-compose)
SQS_ENDPOINT_URL = os.getenv("AWS_ENDPOINT_URL", "http://localstack:4566")
SNS_ENDPOINT_URL = os.getenv("AWS_ENDPOINT_URL", "http://localstack:4566")
QUEUE_URL = os.getenv("QUEUE_URL")
TOPIC_ARN = "arn:aws:sns:us-east-1:000000000000:claims-alert-topic"

def process_message(message_body):
    """Business logic for handling a high-value claim alert."""
    data = json.loads(message_body)
    claim_id = data.get("claim_id")
    amount = data.get("amount")
    
    print(f" [!] ALERT: Processing high-value claim {claim_id} for amount ${amount}")
    
    # In a real app, you might save this to a database (PostgreSQL/DynamoDB)
    # or trigger a manual review workflow.
    return f"High-value claim {claim_id} detected. Amount: ${amount}. Immediate review required."

def start_consumer():
    sqs = boto3.client('sqs', endpoint_url=SQS_ENDPOINT_URL, region_name='us-east-1')
    sns = boto3.client('sns', endpoint_url=SNS_ENDPOINT_URL, region_name='us-east-1')

    print(f"Backend Service started. Listening on {QUEUE_URL}...")

    while True:
        # Long polling SQS
        response = sqs.receive_message(
            QueueUrl=QUEUE_URL,
            MaxNumberOfMessages=5,
            WaitTimeSeconds=5
        )

        messages = response.get('Messages', [])
        for msg in messages:
            alert_text = process_message(msg['Body'])
            
            # Publish to SNS
            sns.publish(
                TopicArn=TOPIC_ARN,
                Message=alert_text,
                Subject="CRITICAL: High-Value Healthcare Claim"
            )
            print(f" [^] SNS Notification Sent.")

            # Delete message from queue so it's not processed again
            sqs.delete_message(
                QueueUrl=QUEUE_URL,
                ReceiptHandle=msg['ReceiptHandle']
            )

        if not messages:
            time.sleep(2)

if __name__ == "__main__":
    start_consumer()