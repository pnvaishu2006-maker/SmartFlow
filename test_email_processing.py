
import json
from unittest.mock import patch
from agent import summarize_email, generate_email_reply
from modules.email_agent import analyze_email_cached

# Sample email
email = {
    "id": "test_001",
    "sender": "customer@example.com",
    "subject": "Product Complaint",
    "body": "I received a damaged product. Please arrange a replacement.",
    "source": "sample"
}

# Clear previous cached analysis
analyze_email_cached.cache_clear()

# Mock Gemini responses
mock_responses = [
    json.dumps({
        "summary": "Customer received a damaged product and requests a replacement.",
        "category": "Complaint"
    }),
    "Dear Customer,\n\nWe are sorry to hear about the issue with your product. Thank you for bringing this to our attention. Our team will review your concern.\n\nRegards,\nSmartFlow Team"
]

with patch(
    "modules.email_agent.generate_ai_response",
    side_effect=mock_responses
):

    summary = summarize_email(email)

    reply = generate_email_reply(email)

print("\nSMARTFLOW EMAIL PROCESSING TEST")
print("================================")

print("\nEmail Summary:")
print(summary)

print("\nGenerated Email Reply:")
print(reply)

if reply["status"] == "success":
    print("\nEmail summarization and reply generation successful!")
else:
    print("\nEmail reply generation failed.")
