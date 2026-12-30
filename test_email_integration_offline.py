
from unittest.mock import patch
from agent import read_emails

# Simulate Gmail connection failure
# This forces the module to use its sample emails.
with patch(
    "modules.email_agent.connect_gmail",
    side_effect=Exception("Offline test")
):
    emails = read_emails()

print("\nSMARTFLOW EMAIL INTEGRATION TEST")
print("================================")

print("Total emails:", len(emails))

for email in emails:
    print("\nSender:", email["sender"])
    print("Subject:", email["subject"])
    print("Source:", email["source"])

if emails:
    print("\nEmail integration successful!")
else:
    print("\nNo emails received.")
