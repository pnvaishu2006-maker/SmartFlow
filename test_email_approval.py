
from unittest.mock import patch

from modules.email_agent import (
    approve_email_reply,
    send_approved_email
)

print("\nSMARTFLOW HUMAN APPROVAL TEST")
print("=============================")

# Create an unapproved email draft
draft = {
    "status": "success",
    "recipient": "customer@example.com",
    "subject": "Re: Product Complaint",
    "body": "We are sorry about the inconvenience.",
    "approval": False
}

# Test 1: Approval remains False when not approved
draft = approve_email_reply(draft, False)

assert draft["approval"] is False

# Test 2: Sending must be blocked without approval
with patch(
    "modules.email_agent.connect_gmail"
) as mock_gmail:

    result = send_approved_email(
        draft["recipient"],
        draft["subject"],
        draft["body"],
        draft["approval"]
    )

    assert result["status"] == "blocked"
    assert mock_gmail.called is False

print("Approval remains False: PASSED")
print("Unapproved email sending blocked: PASSED")
print("Gmail connection was not attempted: PASSED")

print("\nHuman approval protection test PASSED!")
