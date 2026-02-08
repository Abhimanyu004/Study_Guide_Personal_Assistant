import streamlit as st
from datetime import datetime
from core.quizzer import generate_interactive_quiz
from utils.quiz_storage import save_quiz_result
from utils.logger import log_usage
from utils.topic_manager import get_current_topic, update_current_topic

def render_quiz_tab():
    """Render the interactive Quiz tab."""

    st.subheader("🧩 Interactive Quiz")
    st.markdown("Test your knowledge with interactive multiple-choice questions!")

    # Quiz generation form
    if st.session_state.quiz_state is None:
        col1, col2 = st.columns([3, 1])
        with col1:
            # Pre-fill with current topic if available
            current_topic = get_current_topic()
            topic = st.text_input(
                "Topic:",
                value=current_topic,
                placeholder="e.g., Database Normalization, Python OOP, Photosynthesis...",
                key="quiz_topic"
            )
        with col2:
            num_questions = st.slider("Number of Questions:", min_value=1, max_value=10, value=5, key="quiz_num_questions")

        if st.button("🧩 Generate Quiz", type="primary", key="quiz_generate_btn"):
            if not topic or not topic.strip():
                st.warning("⚠️ Please enter a topic!")
            else:
                # Update current topic
                update_current_topic(topic)

                with st.spinner("🧩 Generating quiz..."):
                    try:
                        questions = generate_interactive_quiz(
                            topic=topic,
                            num_questions=num_questions,
                            difficulty=st.session_state.difficulty_level
                        )

                        # Initialize quiz state
                        st.session_state.quiz_state = {
                            "topic": topic,
                            "questions": questions,
                            "user_answers": {},
                            "submitted": set(),
                            "score": 0,
                            "total": len(questions),
                            "difficulty": st.session_state.difficulty_level,
                            "timestamp": datetime.now().isoformat()
                        }

                        st.success(f"✅ Quiz generated! Answer the questions below.")
                        st.rerun()

                    except Exception as e:
                        st.error(f"❌ Error generating quiz: {str(e)}")

    # Display quiz if available
    if st.session_state.quiz_state:
        quiz = st.session_state.quiz_state

        st.divider()
        st.markdown(f"### 📝 Quiz: {quiz['topic']}")
        st.caption(f"Difficulty: {quiz['difficulty']} | Questions: {quiz['total']}")

        # Display each question
        for idx, question in enumerate(quiz["questions"]):
            with st.container():
                st.markdown(f"**Question {idx + 1} of {quiz['total']}**")
                st.markdown(f"{question['question']}")

                # Check if question is submitted
                is_submitted = idx in quiz["submitted"]

                # Radio button for options
                if not is_submitted:
                    answer = st.radio(
                        "Select your answer:",
                        question["options"],
                        key=f"q_{idx}",
                        index=None
                    )

                    # Submit button
                    if st.button("Submit Answer", key=f"submit_{idx}"):
                        if answer is None:
                            st.warning("⚠️ Please select an option!")
                        else:
                            # Store answer
                            quiz["user_answers"][idx] = answer
                            quiz["submitted"].add(idx)

                            # Check if correct
                            if answer == question["correct_answer"]:
                                quiz["score"] += 1

                            st.rerun()
                else:
                    # Show submitted answer with feedback
                    user_answer = quiz["user_answers"][idx]
                    is_correct = user_answer == question["correct_answer"]

                    if is_correct:
                        st.success(f"✅ **Your answer:** {user_answer}")
                        st.success("**Correct!**")
                    else:
                        st.error(f"❌ **Your answer:** {user_answer}")
                        st.info(f"**Correct answer:** {question['correct_answer']}")

                    # Show explanation
                    st.info(f"**Explanation:** {question['explanation']}")

                st.divider()

        # Show final score if all questions are answered
        if len(quiz["submitted"]) == quiz["total"]:
            st.markdown("### 🎯 Quiz Complete!")

            score_percent = (quiz["score"] / quiz["total"] * 100) if quiz["total"] > 0 else 0

            # Display score with color coding
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Score", f"{quiz['score']}/{quiz['total']}")
            with col2:
                st.metric("Percentage", f"{score_percent:.1f}%")
            with col3:
                if score_percent >= 80:
                    st.metric("Grade", "🎉 Excellent")
                elif score_percent >= 60:
                    st.metric("Grade", "👍 Good")
                else:
                    st.metric("Grade", "📚 Keep Learning")

            # Save to history button
            if st.button("💾 Save to History", type="primary", key="quiz_save_history_btn"):
                try:
                    quiz_result = {
                        "timestamp": quiz["timestamp"],
                        "topic": quiz["topic"],
                        "difficulty": quiz["difficulty"],
                        "score": quiz["score"],
                        "total": quiz["total"],
                        "score_percent": score_percent
                    }

                    save_quiz_result(quiz_result)

                    # Also update session state for immediate sidebar update
                    if "quiz_history" not in st.session_state:
                        st.session_state.quiz_history = []
                    st.session_state.quiz_history.append(quiz_result)

                    # Log usage
                    log_usage(
                        mode="Quiz",
                        sub_mode="Interactive",
                        had_pdf=False,
                        prompt_text=f"Topic: {quiz['topic']}, Questions: {quiz['total']}",
                        response_text=f"Score: {quiz['score']}/{quiz['total']} ({score_percent:.1f}%)",
                        visuals_enabled=st.session_state.get("include_visuals", False),
                        difficulty=quiz["difficulty"]
                    )

                    st.success("✅ Quiz result saved to history!")

                except Exception as e:
                    st.error(f"❌ Error saving quiz result: {str(e)}")

            # New quiz button
            if st.button("🆕 Start New Quiz", key="quiz_new_quiz_btn"):
                st.session_state.quiz_state = None
                st.rerun()

    # Display instructions
    with st.expander("ℹ️ How to use"):
        st.markdown("""
        **Interactive Quiz** lets you test your knowledge with immediate feedback!

        **Steps:**
        1. Enter a topic you want to be quizzed on
        2. Choose the number of questions (1-10)
        3. Click "Generate Quiz"
        4. Answer each question by selecting an option
        5. Click "Submit Answer" to check if you're correct
        6. View explanations for each question
        7. Save your results to track your progress

        **Tips:**
        - Adjust the Learning Level in the sidebar to control difficulty
        - Read the explanations to understand why answers are correct
        - Save your quiz results to view progress over time
        - Try different topics to broaden your knowledge
        """)
