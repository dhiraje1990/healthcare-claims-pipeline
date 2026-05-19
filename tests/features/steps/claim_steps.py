from behave import given, when, then
import json
from backend.main import process_message

@given('a healthcare claim with amount {amount}')
def step_impl(context, amount):
    context.claim_data = {
        "claim_id": "BDD-TEST-001",
        "amount": float(amount),
        "patient_id": "PAT-001"
    }

@when('the system processes the claim')
def step_impl(context):
    context.result = process_message(json.dumps(context.claim_data))

@then('an alert message should be generated for the adjuster')
def step_impl(context):
    assert "Immediate review required" in context.result