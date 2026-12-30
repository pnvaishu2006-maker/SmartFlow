
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai


# STEP 1: Load the .env file
BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")


# STEP 2: Read the Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


# STEP 3: Select Gemini model
GEMINI_MODEL = "gemini-2.5-flash"


# STEP 4: Create Gemini client
def get_gemini_client():

    if not GEMINI_API_KEY:
        raise ValueError(
            "Gemini API key is missing. Check your .env file."
        )

    client = genai.Client(
        api_key=GEMINI_API_KEY
    )

    return client


# STEP 5: Send prompt to Gemini
def get_gemini_response(prompt):

    if not prompt or not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    try:
        client = get_gemini_client()

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        return response.text

    except Exception as error:
        raise RuntimeError(
            f"Gemini API request failed: {error}"
        ) from error
