from botocore.config import Config
import json
import random
import uuid
from datetime import datetime, timedelta
import boto3

# Configuration for LocalStack
S3_ENDPOINT_URL = "http://127.0.0.1:4566"
BUCKET_NAME = "raw-claims-bucket"

# Mock Data Constants
DIAGNOSIS_CODES = ["I10", "E11.9", "Z00.00", "M54.5", "J06.9"] # Real ICD-10 codes
PROVIDERS = ["HOSPITAL_A", "CLINIC_B", "DIAGNOSTICS_C"]

def generate_mock_claim():
    """Generates a single healthcare claim JSON."""
    return {
        "claim_id": str(uuid.uuid4()),
        "patient_id": f"PAT-{random.randint(1000, 9999)}",
        "provider_id": random.choice(PROVIDERS),
        "date_of_service": (datetime.now() - timedelta(days=random.randint(1, 30))).strftime("%Y-%m-%d"),
        "claim_amount": round(random.uniform(100.0, 75000.0), 2), # Note: some high values for our logic
        "diagnosis_code": random.choice(DIAGNOSIS_CODES),
        "submitted_at": datetime.now().isoformat()
    }

def upload_to_s3(data, count):
    """Uploads the generated data to LocalStack S3."""
    # Note: Using 'test' credentials for LocalStack
    s3 = boto3.client(
        's3', 
        endpoint_url=S3_ENDPOINT_URL, 
        aws_access_key_id="test", 
        aws_secret_access_key="test", 
        region_name="us-east-1",
        config=Config(s3={'addressing_style': 'path'})
    )
    
    file_name = f"claims_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    # In a real PySpark scenario, it's often better to have a list of JSON objects
    # line by line (JSONL format)
    json_data = "\n".join([json.dumps(d) for d in data])
    
    try:
        s3.put_object(Bucket=BUCKET_NAME, Key=file_name, Body=json_data)
        print(f"Successfully uploaded {count} claims to {BUCKET_NAME}/{file_name}")
    except Exception as e:
        print(f"Error uploading to S3: {e}")

if __name__ == "__main__":
    num_claims = 50
    claims_list = [generate_mock_claim() for _ in range(num_claims)]
    upload_to_s3(claims_list, num_claims)