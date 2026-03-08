import streamlit as st
import time
from utils.topic_manager import get_current_topic, clear_current_topic

def sidebar_ui():
    """Enhanced sidebar with Configuration, Session Management, and Quick Stats."""

    # Current Topic Display
    current_topic = get_current_topic()
    if current_topic:
        st.sidebar.markdown("### 📚 Current Topic")
        st.sidebar.info(f"**{current_topic}**")
        if st.sidebar.button("🗑️ Clear Topic", key="clear_topic_btn"):
            clear_current_topic()
            st.rerun()
        st.sidebar.divider()

    # Configuration Section
    st.sidebar.markdown("### ⚙️ Configuration")

    st.session_state.input_method = st.sidebar.radio(
        "Input Method:",
        ["Text Input", "PDF Upload"],
        index=0 if st.session_state.input_method == "Text Input" else 1
    )

    st.session_state.difficulty_level = st.sidebar.selectbox(
        "Learning Level:",
        ["Easy", "Medium", "Hard"],
        index=["Easy", "Medium", "Hard"].index(st.session_state.difficulty_level)
    )

    # Visuals toggle
    st.sidebar.markdown("### 📊 Visuals")
    if "include_visuals" not in st.session_state:
        st.session_state.include_visuals = False
    st.session_state.include_visuals = st.sidebar.checkbox(
        "Include visuals when helpful",
        value=st.session_state.include_visuals
    )

    # Session Management
    st.sidebar.markdown("### 🔄 Session Management")
    if st.sidebar.button("🆕 New Chat"):
        # Clear all states except history
        st.session_state.messages = {}
        st.session_state.pdf_content = None
        st.session_state.user_focus = ""
        st.session_state.quiz_state = None
        st.session_state.flashcard_state = None
        clear_current_topic()
        # Keep quiz_history intact

        # Success message that auto-disappears after 2 seconds
        success_placeholder = st.sidebar.empty()
        with success_placeholder.container():
            st.success("Started a new chat!")
        time.sleep(2)
        success_placeholder.empty()

    # Quick Stats
    st.sidebar.markdown("### 📈 Quick Stats")
    if st.session_state.quiz_history:
        total_quizzes = len(st.session_state.quiz_history)
        avg_score = sum(q.get("score_percent", 0) for q in st.session_state.quiz_history) / total_quizzes
        best_score = max(q.get("score_percent", 0) for q in st.session_state.quiz_history)

        st.sidebar.metric("Total Quizzes", total_quizzes)
        st.sidebar.metric("Average Score", f"{avg_score:.1f}%")
        st.sidebar.metric("Best Score", f"{best_score:.1f}%")
    else:
        st.sidebar.info("Complete a quiz to see stats!")

    st.sidebar.divider()
    st.sidebar.caption("✨ AILA - AI-Integrated Learning Assistant")
