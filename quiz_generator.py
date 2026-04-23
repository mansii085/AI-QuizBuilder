"""
Quiz Generator
--------------
Generates quiz questions using the Gemini API.
Builds a structured prompt, sends it to the API handler, and parses
the JSON response into a list of question dictionaries.

Also provides a Q&A function that answers topic-based questions.
"""

import json
import re
from api_handler import call_gemini

# Supported academic subjects (5+ as mentioned in the resume)
SUBJECTS = [
    "Mathematics",
    "Science",
    "History",
    "Geography",
    "Computer Science",
    "General Knowledge",
]

DIFFICULTIES = ["Easy", "Medium", "Hard"]


def build_quiz_prompt(subject: str, difficulty: str, num_questions: int) -> str:
    """Build the prompt sent to Gemini to generate quiz questions."""
    return f"""
You are an educational quiz generator.

Generate {num_questions} multiple-choice quiz questions on the subject
"{subject}" at "{difficulty}" difficulty.

Return ONLY a valid JSON array. No extra text, no markdown fences.
Each item must have exactly this structure:
{{
  "question": "The question text",
  "options": ["option A", "option B", "option C", "option D"],
  "answer": "the exact text of the correct option",
  "explanation": "a short 1-2 sentence explanation of the correct answer"
}}

Rules:
- Provide exactly 4 options per question.
- "answer" must match one of the options exactly.
- Keep questions clear and age-appropriate for a student.
- Do NOT include numbering inside the question text.
""".strip()


def _extract_json(text: str) -> str:
    """
    Gemini usually returns a clean JSON array, but sometimes wraps it
    in ```json ... ``` fences or adds prose before/after. This helper
    finds the JSON array inside the response so json.loads works reliably.
    """
    text = text.strip()

    # Case 1: wrapped in markdown fences — strip them
    fence_match = re.search(r"```(?:json)?\s*(.*?)\s*```", text, re.DOTALL)
    if fence_match:
        text = fence_match.group(1).strip()

    # Case 2: there's prose before/after the JSON — find the outermost array
    start = text.find("[")
    end = text.rfind("]")
    if start != -1 and end != -1 and end > start:
        text = text[start : end + 1]

    return text.strip()


def generate_quiz(subject: str, difficulty: str, num_questions: int = 5) -> list:
    """
    Generate quiz questions.

    Returns:
        A list of dicts with keys: question, options, answer, explanation.
    """
    prompt = build_quiz_prompt(subject, difficulty, num_questions)
    raw = call_gemini(prompt)
    clean = _extract_json(raw)
    questions = json.loads(clean)
    return questions


def ask_question(topic: str, question: str) -> str:
    """
    Q&A module: ask a topic-based question and get an AI-generated explanation.

    Args:
        topic: The subject/topic the question is about.
        question: The user's question.

    Returns:
        A plain-text explanation from Gemini.
    """
    prompt = f"""
You are a helpful study tutor for the topic "{topic}".

Answer the following question clearly and simply, as if explaining to a student.
Keep the answer concise (3-5 short paragraphs maximum) and use simple examples
where useful.

Question: {question}
""".strip()
    return call_gemini(prompt)
