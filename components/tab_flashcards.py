import streamlit as st
from core.flashcards import generate_flashcards
from utils.logger import log_usage
from utils.topic_manager import get_current_topic, update_current_topic

def render_flashcards_tab():
    """Render the Flashcards tab with interactive card display."""

    st.subheader("🃏 Study Flashcards")
    st.markdown("Generate interactive flashcards to test your knowledge!")

    # Input form
    col1, col2 = st.columns([3, 1])
    with col1:
        # Pre-fill with current topic if available
        current_topic = get_current_topic()
        topic = st.text_input(
            "Topic:",
            value=current_topic,
            placeholder="e.g., Database Normalization, Python OOP, Photosynthesis...",
            key="flashcards_topic"
        )
    with col2:
        num_cards = st.slider("Number of Cards:", min_value=1, max_value=10, value=5, key="flashcards_num_cards")

    # Generate button
    if st.button("🃏 Generate Flashcards", type="primary", key="flashcards_generate_btn"):
        if not topic or not topic.strip():
            st.warning("⚠️ Please enter a topic!")
        else:
            # Update current topic
            update_current_topic(topic)

            with st.spinner("🃏 Generating flashcards..."):
                try:
                    flashcards = generate_flashcards(
                        topic=topic,
                        num_cards=num_cards,
                        difficulty=st.session_state.difficulty_level
                    )

                    # Store in session state
                    st.session_state.flashcard_state = {
                        "topic": topic,
                        "flashcards": flashcards,
                        "difficulty": st.session_state.difficulty_level
                    }

                    st.success(f"✅ Generated {len(flashcards)} flashcards!")

                    # Log usage
                    log_usage(
                        mode="Flashcards",
                        sub_mode=None,
                        had_pdf=False,
                        prompt_text=f"Topic: {topic}, Cards: {num_cards}",
                        response_text=f"Generated {len(flashcards)} flashcards",
                        visuals_enabled=st.session_state.get("include_visuals", False),
                        difficulty=st.session_state.difficulty_level
                    )

                except Exception as e:
                    st.error(f"❌ Error generating flashcards: {str(e)}")

    # Display flashcards if available
    if st.session_state.flashcard_state:
        st.divider()
        flashcard_data = st.session_state.flashcard_state
        st.markdown(f"### 📚 Flashcards: {flashcard_data['topic']}")
        st.caption(f"Difficulty: {flashcard_data['difficulty']}")

        # Initialize flip states if not exists
        if "flashcard_flipped" not in st.session_state:
            st.session_state.flashcard_flipped = {}

        # Display each flashcard
        for idx, card in enumerate(flashcard_data["flashcards"]):
            card_key = f"card_{idx}"

            # Card container
            with st.container():
                st.markdown(f"**Card {idx + 1} of {len(flashcard_data['flashcards'])}**")

                # Question (always visible)
                st.info(f"**Q:** {card['question']}")

                # Toggle button for answer
                if card_key not in st.session_state.flashcard_flipped:
                    st.session_state.flashcard_flipped[card_key] = False

                if st.session_state.flashcard_flipped[card_key]:
                    # Show answer
                    st.success(f"**A:** {card['answer']}")
                    if st.button("🔄 Hide Answer", key=f"hide_{card_key}"):
                        st.session_state.flashcard_flipped[card_key] = False
                        st.rerun()
                else:
                    # Show button to reveal answer
                    if st.button("👁️ Show Answer", key=f"show_{card_key}"):
                        st.session_state.flashcard_flipped[card_key] = True
                        st.rerun()

                st.divider()

        # Feedback section
        st.markdown("**How were these flashcards?**")
        col1, col2, col3 = st.columns([1, 1, 2])
        with col1:
            if st.button("👍 Helpful", key="fb_flashcards_yes"):
                st.success("Thank you for your feedback!")
        with col2:
            if st.button("👎 Not Helpful", key="fb_flashcards_no"):
                st.info("We appreciate your input!")
        with col3:
            if st.button("🆕 Generate New Set", key="new_flashcards"):
                st.session_state.flashcard_state = None
                st.session_state.flashcard_flipped = {}
                st.rerun()

    # Display instructions
    with st.expander("ℹ️ How to use"):
        st.markdown("""
        **Flashcards** help you memorize and test your knowledge through active recall.

        **Steps:**
        1. Enter a topic you want to study
        2. Choose the number of flashcards (1-10)
        3. Click "Generate Flashcards"
        4. Click "Show Answer" to reveal each answer
        5. Test yourself before revealing the answer!

        **Tips:**
        - Adjust the Learning Level in the sidebar to control difficulty
        - Try to answer each question before revealing the answer
        - Review cards multiple times for better retention
        - Generate new sets to cover different aspects of the topic
        """)
