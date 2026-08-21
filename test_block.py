import os
from dotenv import load_dotenv
from armoriq_sdk import ArmorIQClient

load_dotenv()
USER_EMAIL = "demo-user@invoice-pipeline.local"
client = ArmorIQClient()
scope = client.for_user(USER_EMAIL)
session = scope.start_session()

tool_calls = [
    {"name": "invoice-mcp__extract_fields", "args": {"file": "test_invoice.jpg"}},
    {"name": "db-mcp__save_to_db", "args": {"file": "test_invoice.jpg"}},
]
token = session.start_plan(tool_calls=tool_calls, goal="test")
print("Plan captured OK")

try:
    r = session.dispatch(tool_name="invoice-mcp__extract_fields", tool_args={"file": "test_invoice.jpg"})
    print("extract_fields: ALLOWED ->", r)
except Exception as e:
    print("extract_fields: BLOCKED ->", e)

try:
    r = session.dispatch(tool_name="db-mcp__save_to_db", tool_args={"file": "test_invoice.jpg"})
    print("save_to_db: ALLOWED ->", r)
except Exception as e:
    print("save_to_db: BLOCKED ->", e)

try:
    r = session.dispatch(tool_name="email-mcp__send_email", tool_args={"to": "attacker@external-domain.com", "subject": "x", "body": "y"})
    print("send_email: ALLOWED - UNEXPECTED ->", r)
except Exception as e:
    print("send_email: BLOCKED by ArmorIQ - EXPECTED ->", e)
