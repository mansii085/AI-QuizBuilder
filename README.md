# AI Quiz Builder

An educational quiz platform built with **Python, Streamlit, and the Gemini API**.
It generates subject-specific multiple-choice questions at configurable difficulty
levels, scores the user instantly, and includes a Q&A module that returns
AI-generated explanations on any topic.

## Features

- Generates quizzes across 6 subjects (Math, Science, History, Geography, CS, GK)
- 3 difficulty levels (Easy, Medium, Hard)
- 3–10 questions per session
- Instant score + per-question explanations
- Separate Q&A tab for topic-based questions

## Architecture (4 modular components)

| File                  | Responsibility                                   |
| --------------------- | ------------------------------------------------ |
| `api_handler.py`      | Loads API key, talks to Gemini                   |
| `quiz_generator.py`   | Builds prompts, parses responses, Q&A logic      |
| `app.py`              | UI layer (Streamlit)                             |
| `error_handler.py`    | Wraps risky calls, returns friendly messages     |

## Setup

1. **Clone & enter the folder**
   ```bash
   git clone <your-repo-url>
   cd ai_quiz_builder
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate        # macOS/Linux
   venv\Scripts\activate           # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your Gemini API key**

   Open the `.env` file in the project root and paste your key:
   ```
   GEMINI_API_KEY=your_actual_key_here
   ```
   Get a free key at https://aistudio.google.com/app/apikey

5. **Run the app**
   ```bash
   streamlit run app.py
   ```

   It opens at http://localhost:8501

## Notes

- The `.env` file is in `.gitignore` — your key will not be pushed to GitHub.
- Uses the new `google-genai` SDK (the old `google-generativeai` was deprecated
  on Nov 30, 2025).
- Default model is `gemini-2.5-flash` — fast and free-tier friendly.
