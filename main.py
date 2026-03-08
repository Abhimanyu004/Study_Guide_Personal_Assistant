import streamlit as st
from components.sidebar import sidebar_ui
from PIL import Image

img = Image.open("assets/sgpa_logo.png")
st.set_page_config(page_title="AILA", page_icon=img, layout="wide")

# Initialize session state
if "pdf_content" not in st.session_state:
    st.session_state.pdf_content = None
if "user_focus" not in st.session_state:
    st.session_state.user_focus = ""
if "difficulty_level" not in st.session_state:
    st.session_state.difficulty_level = "Medium"
if "input_method" not in st.session_state:
    st.session_state.input_method = "Text Input"
if "quiz_state" not in st.session_state:
    st.session_state.quiz_state = None
if "flashcard_state" not in st.session_state:
    st.session_state.flashcard_state = None
if "quiz_history" not in st.session_state:
    st.session_state.quiz_history = []
if "messages" not in st.session_state:
    st.session_state.messages = {}
if "current_topic" not in st.session_state:
    st.session_state.current_topic = ""

# Sidebar
sidebar_ui()

# Header
st.title("AI - Integrated Learning Assistant")

st.divider()

# Tab navigation
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "💡 Explain",
    "📰 Summary",
    "🧩 Quiz",
    "🃏 Flashcards",
    "🔑 Key Points",
    "📊 Progress"
])

with tab1:
    from components.tab_explain import render_explain_tab
    render_explain_tab()

with tab2:
    from components.tab_summary import render_summary_tab
    render_summary_tab()

with tab3:
    from components.tab_quiz import render_quiz_tab
    render_quiz_tab()

with tab4:
    from components.tab_flashcards import render_flashcards_tab
    render_flashcards_tab()

with tab5:
    from components.tab_keypoints import render_keypoints_tab
    render_keypoints_tab()

with tab6:
    from components.tab_progress import render_progress_tab
    render_progress_tab()

# Footer
st.divider()
st.markdown(
    "<p style='text-align: center; color: gray; font-size: 14px;'>made by Abhimanyu and Bharath</p>",
    unsafe_allow_html=True
)