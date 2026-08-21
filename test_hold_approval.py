import os
from dotenv import load_dotenv
from armoriq_sdk import ArmorIQClient
from armoriq_sdk.exceptions import PolicyHoldException, PolicyBlockedException

load_dotenv()
USER_EMAIL = "demo-user@invoice-pipeline.local"
client = ArmorIQClient()
scope = client.for_user(USER_EMAIL)
session = scope.start_session()

tool_calls = [
    {"name": "invoice-mcp__extract_fields", "args": {"file": "X51008099089.jpg"}},
    {"name": "db-mcp__save_to_db", "args": {"file": "X51008099089.jpg", "amount": 99999}},
]
token = session.start_plan(tool_calls=tool_calls, goal="high value save - needs approval")
print("Plan captured OK")

try:
    result = session.dispatch(tool_name="db-mcp__save_to_db", tool_args={"file": "X51008099089.jpg", "amount": 99999})
    print("ALLOWED immediately ->", result)
except PolicyHoldException as hold:
    delegation_id = getattr(hold, "delegation_id", None) or str(hold)
    print("HELD by Policy. delegation_id =", delegation_id)
    print("Waiting for approval from dashboard...")
    status = session.await_approval(delegation_id, timeout=120, interval=5)
    print("Approval status:", status)
    result = session.dispatch(tool_name="db-mcp__save_to_db", tool_args={"file": "X51008099089.jpg", "amount": 99999})
    print("ALLOWED after approval ->", result)
except PolicyBlockedException as blocked:
    print("BLOCKED outright ->", blocked)
except Exception as e:
    print("Other error ->", e)
