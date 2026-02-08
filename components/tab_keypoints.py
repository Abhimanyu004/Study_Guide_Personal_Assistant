import streamlit as st
from core.keypoints import extract_key_points
from components.pdf_handler import handle_pdf_upload
from utils.logger import log_usage
from utils.topic_manager import get_current_topic

def render_keypoints_tab():
    """Render the Key Points tab with form-based interface."""

    st.subheader("🔑 Extract Key Points")
    st.markdown("Extract the most important key points from your study materials!")

    # Show current topic if available
    current_topic = get_current_topic()
    if current_topic:
        st.info(f"📚 Current Topic: **{current_topic}**\nProvide text or upload a PDF about this topic below.")

    # PDF upload option
    if st.session_state.input_method == "PDF Upload":
        pdf_text, user_focus, summarize_clicked = handle_pdf_upload(key_prefix="keypoints")
        if summarize_clicked and pdf_text:
            st.session_state.pdf_content = pdf_text
            st.session_state.user_focus = user_focus
            st.success("✅ PDF loaded! Click 'Extract Key Points' below.")

    # Text input option
    text_input = ""
    if st.session_state.input_method == "Text Input":
        text_input = st.text_area(
            "Paste your text here:",
            height=200,
            placeholder="Enter the content you want to extract key points from...",
            key="keypoints_text_input"
        )

    # Extract button
    if st.button("🔑 Extract Key Points", type="primary", key="keypoints_extract_btn"):
        # Determine source text
        source_text = None
        if st.session_state.input_method == "PDF Upload":
            source_text = st.session_state.get("pdf_content")
        else:
            source_text = text_input

        if not source_text or not source_text.strip():
            st.warning("⚠️ Please provide some text to extract key points from!")
        else:
            with st.spinner("🔑 Extracting key points..."):
                try:
                    key_points = extract_key_points(
                        source_text,
                        difficulty=st.session_state.difficulty_level
                    )

                    # Display results
                    st.divider()
                    st.markdown("### 📋 Key Points")
                    st.markdown(key_points)

                    # Log usage
                    log_usage(
                        mode="Key Points",
                        sub_mode=None,
                        had_pdf=(st.session_state.input_method == "PDF Upload"),
                        prompt_text=source_text[:100] + "..." if len(source_text) > 100 else source_text,
                        response_text=key_points,
                        visuals_enabled=st.session_state.get("include_visuals", False),
                        difficulty=st.session_state.difficulty_level
                    )

                    # Feedback buttons
                    st.divider()
                    st.markdown("**Was this helpful?**")
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("👍 Helpful", key="fb_keypoints_yes"):
                            st.success("Thank you for your feedback!")
                    with col2:
                        if st.button("👎 Not Helpful", key="fb_keypoints_no"):
                            st.info("We appreciate your input! Please let us know how we can improve.")

                except Exception as e:
                    st.error(f"❌ Error extracting key points: {str(e)}")

    # Display instructions
    with st.expander("ℹ️ How to use"):
        st.markdown("""
        **Key Points Extraction** helps you quickly identify the most important information from your study materials.

        **Steps:**
        1. Choose your input method in the sidebar (Text Input or PDF Upload)
        2. Provide your content (paste text or upload PDF)
        3. Click "Extract Key Points"
        4. Review the extracted key points

        **Tips:**
        - Adjust the Learning Level in the sidebar to control the complexity
        - Use Easy for fundamental concepts
        - Use Medium for balanced coverage
        - Use Hard for advanced, detailed points
        """)
