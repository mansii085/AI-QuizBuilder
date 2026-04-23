"""
Error Handler
-------------
Wraps risky operations (API calls, JSON parsing) and converts raw exceptions
into user-friendly messages shown in the Streamlit UI.
"""

import json


def safe_run(func, *args, **kwargs):
    """
    Run a function safely.

    Returns:
        A tuple (success: bool, result_or_error_message).
        - On success: (True, result)
        - On failure: (False, friendly_error_message)
    """
    try:
        result = func(*args, **kwargs)
        return True, result

    except json.JSONDecodeError:
        # Note: JSONDecodeError inherits from ValueError, so it MUST be caught first.
        return False, (
            "The AI response could not be parsed into a quiz. "
            "Please try again — sometimes the model returns malformed JSON."
        )

    except ValueError as e:
        # Missing API key or similar config problem
        return False, f"Configuration error: {e}"

    except Exception as e:
        # Catch-all for network errors, quota errors, etc.
        return False, f"Something went wrong: {type(e).__name__}: {e}"
