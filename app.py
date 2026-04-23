"""
UI Layer (Streamlit App)
------------------------
The main entry point. Provides two tabs:
  1. Quiz  - generate a quiz, answer questions, see instant score.
  2. Q&A   - ask a topic-based question, get an AI explanation.

Run with:  streamlit run app.py
"""

import streamlit as st

from quiz_generator import SUBJECTS, DIFFICULTIES, generate_quiz, ask_question
from error_handler import safe_run


# ---------- Page setup ----------
st.set_page_config(page_title="AI Quiz Builder", page_icon="📝", layout="centered")
st.title("📝 AI Quiz Builder")
st.caption("Generate subject-specific quizzes and ask questions, powered by Gemini.")


# ---------- Session state defaults ----------
def init_state():
    defaults = {
        "quiz": None,          # list of question dicts
        "answers": {},         # index -> chosen option
        "submitted": False,    # has the user submitted the quiz
        "subject": SUBJECTS[0],
        "difficulty": DIFFICULTIES[0],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


init_state()


# ---------- Tabs ----------
tab_quiz, tab_qa = st.tabs(["🧠 Take a Quiz", "💬 Ask a Question"])


# ========================================================================
# TAB 1: QUIZ
# ========================================================================
with tab_quiz:
    st.subheader("Generate a new quiz")

    col1, col2, col3 = st.columns(3)
    with col1:
        subject = st.selectbox("Subject", SUBJECTS, key="subject_select")
    with col2:
        difficulty = st.selectbox("Difficulty", DIFFICULTIES, key="difficulty_select")
    with col3:
        num_questions = st.number_input(
            "Questions", min_value=3, max_value=10, value=5, step=1
        )

    if st.button("🚀 Generate Quiz", type="primary"):
        with st.spinner("Generating quiz with Gemini..."):
            ok, result = safe_run(generate_quiz, subject, difficulty, num_questions)

        if ok:
            st.session_state.quiz = result
            st.session_state.answers = {}
            st.session_state.submitted = False
            st.success(f"Generated {len(result)} questions!")
        else:
            st.error(result)

    # Show the quiz if one exists
    if st.session_state.quiz:
        st.divider()
        st.subheader(f"{subject} Quiz — {difficulty}")

        for idx, q in enumerate(st.session_state.quiz):
            st.markdown(f"**Q{idx + 1}. {q['question']}**")
            choice = st.radio(
                label=f"Choose your answer for Q{idx + 1}",
                options=q["options"],
                key=f"q_{idx}",
                index=None,
                label_visibility="collapsed",
            )
            st.session_state.answers[idx] = choice
            st.write("")  # small spacer

        # Submit
        if not st.session_state.submitted:
            if st.button("✅ Submit Answers"):
                # Make sure every question has an answer
                unanswered = [
                    i + 1
                    for i in range(len(st.session_state.quiz))
                    if st.session_state.answers.get(i) is None
                ]
                if unanswered:
                    st.warning(
                        f"Please answer all questions. Missing: {unanswered}"
                    )
                else:
                    st.session_state.submitted = True
                    st.rerun()

        # Show results
        if st.session_state.submitted:
            st.divider()
            correct = 0
            for idx, q in enumerate(st.session_state.quiz):
                user_ans = st.session_state.answers.get(idx)
                is_right = user_ans == q["answer"]
                if is_right:
                    correct += 1
                    st.success(f"Q{idx + 1}: Correct ✅  —  {q['answer']}")
                else:
                    st.error(
                        f"Q{idx + 1}: Wrong ❌  —  "
                        f"Your answer: *{user_ans}*  |  Correct: **{q['answer']}**"
                    )
                with st.expander("Explanation"):
                    st.write(q.get("explanation", "No explanation provided."))

            total = len(st.session_state.quiz)
            pct = round(correct / total * 100)
            st.divider()
            st.metric("Your Score", f"{correct} / {total}", f"{pct}%")

            if st.button("🔄 Start a new quiz"):
                st.session_state.quiz = None
                st.session_state.answers = {}
                st.session_state.submitted = False
                st.rerun()


# ========================================================================
# TAB 2: Q&A
# ========================================================================
with tab_qa:
    st.subheader("Ask a topic-based question")
    st.caption("Get an AI-generated explanation on any topic.")

    qa_topic = st.selectbox("Topic", SUBJECTS, key="qa_topic")
    qa_question = st.text_area(
        "Your question",
        placeholder="e.g. Explain the Pythagorean theorem with a simple example.",
        height=100,
    )

    if st.button("🔍 Get Answer"):
        if not qa_question.strip():
            st.warning("Please type a question first.")
        else:
            with st.spinner("Thinking..."):
                ok, result = safe_run(ask_question, qa_topic, qa_question.strip())
            if ok:
                st.markdown("### Answer")
                st.write(result)
            else:
                st.error(result)


# ---------- Footer ----------
st.divider()
st.caption("Built with Streamlit + Gemini API")
