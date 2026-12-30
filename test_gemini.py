
from config import get_gemini_response

# Send a question to Gemini
prompt = "What is an AI agent? Explain in three simple sentences."

try:
    answer = get_gemini_response(prompt)

    print("\nGemini Response:")
    print(answer)

except Exception as error:
    print("\nSomething went wrong:")
    print(error)
