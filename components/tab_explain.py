import streamlit as st
from core.explainer import explain_concept
from components.pdf_handler import handle_pdf_upload
from utils.logger import log_usage
from utils.topic_manager import extract_topic_from_text, update_current_topic

def get_previous_messages_summary(messages, limit=3):
    """Get summary of previous messages for context."""
    context_messages = messages[-2*limit:]
    return "\n".join(f"{m['role'].capitalize()}: {m['content']}" for m in context_messages)

def render_explain_tab():
    """Render the Explain tab with chat interface."""

    st.subheader("💡 Explain Concepts")
    st.markdown("Ask me to explain any concept in simple terms!")

    # Initialize messages for this tab
    if "explain" not in st.session_state.messages:
        st.session_state.messages["explain"] = []

    # PDF upload option (if input method is PDF Upload)
    if st.session_state.input_method == "PDF Upload":
        pdf_text, user_focus, summarize_clicked = handle_pdf_upload(key_prefix="explain")
        if summarize_clicked and pdf_text:
            st.session_state.pdf_content = pdf_text
            st.session_state.user_focus = user_focus
            st.success("✅ PDF loaded! You can now ask questions about it.")

    # Display chat history
    for msg in st.session_state.messages["explain"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    prompt = st.chat_input("Type your question or concept to explain...")
    if prompt:
        # Extract and update topic
        topic = extract_topic_from_text(prompt)
        if topic:
            update_current_topic(topic)

        # Add user message
        st.session_state.messages["explain"].append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get previous context
        previous_context = get_previous_messages_summary(st.session_state.messages["explain"][:-1], limit=3)

        # Generate response
        assistant_response = ""
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            try:
                with st.spinner("💡 Study Buddy is thinking..."):
                    assistant_response = explain_concept(prompt, previous_context)

                response_placeholder.markdown(assistant_response)

                # Log usage
                log_usage(
                    mode="Explain",
                    sub_mode=None,
                    had_pdf=bool(st.session_state.get("pdf_content")),
                    prompt_text=prompt,
                    response_text=assistant_response,
                    visuals_enabled=st.session_state.get("include_visuals", False),
                    difficulty=st.session_state.difficulty_level
                )

                # Feedback buttons
                st.markdown("**Was this response helpful?**")
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("👍 Helpful", key=f"fb_explain_yes_{len(st.session_state.messages['explain'])}"):
                        st.success("Thank you for your feedback!")
                with col2:
                    if st.button("👎 Not Helpful", key=f"fb_explain_no_{len(st.session_state.messages['explain'])}"):
                        st.info("We appreciate your input! Please let us know how we can improve.")

            except Exception as e:
                assistant_response = (
                    "❌ Sorry, there was an error processing your request. "
                    "Please try again in a few seconds.\n\n"
                    f"Error: {str(e)}"
                )
                response_placeholder.markdown(assistant_response)

        # Add assistant response to messages
        st.session_state.messages["explain"].append({"role": "assistant", "content": assistant_response})
