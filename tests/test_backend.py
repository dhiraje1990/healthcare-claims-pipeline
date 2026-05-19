import pytest
import json
from backend.main import process_message

def test_process_message_format():
    # GIVEN a mock SQS message body
    mock_body = json.dumps({
        "claim_id": "123-ABC",
        "amount": 99000.0,
        "patient_id": "PAT-99",
        "reason": "HIGH_VALUE_CLAIM"
    })
    
    # WHEN we process it
    result = process_message(mock_body)
    
    # THEN it should return a correctly formatted alert string
    assert "123-ABC" in result
    assert "$99000.0" in result
    assert "Immediate review required" in result

def test_process_message_missing_data():
    # GIVEN a message with missing fields
    mock_body = json.dumps({"claim_id": "ERR-001"})
    
    # WHEN/THEN it should handle it gracefully or return None
    result = process_message(mock_body)
    assert "None" in result # Or however your logic handles it