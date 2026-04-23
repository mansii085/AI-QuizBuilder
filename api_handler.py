"""
API Handler
-----------
Handles all communication with the Gemini API.
Loads the API key from the .env file and provides a single function
that sends a prompt and returns the response text.
"""

import os
from dotenv import load_dotenv
from google import genai

# Load variables from .env file into environment
load_dotenv()

# Read the API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Create the client once (reused across calls)
_client = None


def get_client():
    """Create and return the Gemini client. Raises error if key missing."""
    global _client
    if not GEMINI_API_KEY or GEMINI_API_KEY.strip() in ("", "your_api_key_here"):
        raise ValueError(
            "GEMINI_API_KEY not set. Open the .env file and replace "
            "'your_api_key_here' with your real key from "
            "https://aistudio.google.com/app/apikey"
        )
    if _client is None:
        _client = genai.Client(api_key=GEMINI_API_KEY)
    return _client


def call_gemini(prompt: str, model: str = "gemini-2.5-flash") -> str:
    """
    Send a prompt to Gemini and return the response text.

    Args:
        prompt: The text prompt to send.
        model: The Gemini model to use (default: gemini-2.5-flash).

    Returns:
        The response text from Gemini.
    """
    client = get_client()
    response = client.models.generate_content(
        model=model,
        contents=prompt,
    )
    return response.text
