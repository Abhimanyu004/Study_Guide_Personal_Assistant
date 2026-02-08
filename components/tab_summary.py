import streamlit as st
from core.summarizer import summarize_text
from components.pdf_handler import handle_pdf_upload
from utils.logger import log_usage
from utils.topic_manager import extract_topic_from_text, update_current_topic

def get_previous_messages_summary(messages, limit=3):
    """Get summary of previous messages for context."""
    context_messages = messages[-2*limit:]
    return "\n".join(f"{m['role'].capitalize()}: {m['content']}" for m in context_messages)

def render_summary_tab():
    """Render the Summary tab with chat interface."""

    st.subheader("📰 Summarize Content")
    st.markdown("Get concise, exam-ready summaries of your study materials!")

    # Initialize messages for this tab
    if "summary" not in st.session_state.messages:
        st.session_state.messages["summary"] = []

    # PDF upload option
    if st.session_state.input_method == "PDF Upload":
        pdf_text, user_focus, summarize_clicked = handle_pdf_upload(key_prefix="summary")
        if summarize_clicked and pdf_text:
            st.session_state.pdf_content = pdf_text
            st.session_state.user_focus = user_focus
            st.success("✅ PDF loaded! You can now ask questions about it or request a summary.")

    # Display chat history
    for msg in st.session_state.messages["summary"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    prompt = st.chat_input("Type your text to summarize or ask follow-up questions...")
    if prompt:
        # Extract and update topic (if not a follow-up question)
        pdf = st.session_state.get("pdf_content")
        if not pdf:  # Only extract from prompt if no PDF
            topic = extract_topic_from_text(prompt)
            if topic:
                update_current_topic(topic)

        # Add user message
        st.session_state.messages["summary"].append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get previous context
        previous_context = get_previous_messages_summary(st.session_state.messages["summary"][:-1], limit=3)

        # Generate response
        assistant_response = ""
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            try:
                with st.spinner("📰 Study Buddy is summarizing..."):
                    # Use uploaded PDF if available
                    pdf = st.session_state.get("pdf_content")
                    user_focus = st.session_state.get("user_focus", "")

                    # Detect follow-up question
                    p = prompt.strip()
                    first_word = p.split()[0].lower() if p else ""
                    is_short = len(p.split()) <= 12
                    is_question = p.endswith("?") or first_word in ("what", "why", "how", "when", "which", "who", "where", "explain", "describe")
                    is_followup = bool(p) and (is_short or is_question)

                    if pdf:
                        # If follow-up and there is prior assistant content, prefer adapting the previous summary
                        if is_followup:
                            extra = f"Follow-up question: {p}. Use the previous assistant response and the PDF content to answer concisely."
                        else:
                            extra = p or user_focus

                        assistant_response = summarize_text(
                            text=pdf,
                            previous_context=previous_context,
                            user_focus=user_focus,
                            extra_instruction=extra
                        )
                    else:
                        # No PDF loaded - summarize the user's prompt directly
                        assistant_response = summarize_text(p, previous_context)

                response_placeholder.markdown(assistant_response)

                # Log usage
                log_usage(
                    mode="Summary",
                    sub_mode=None,
                    had_pdf=bool(pdf),
                    prompt_text=prompt,
                    response_text=assistant_response,
                    visuals_enabled=st.session_state.get("include_visuals", False),
                    difficulty=st.session_state.difficulty_level
                )

                # Feedback buttons
                st.markdown("**Was this response helpful?**")
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("👍 Helpful", key=f"fb_summary_yes_{len(st.session_state.messages['summary'])}"):
                        st.success("Thank you for your feedback!")
                with col2:
                    if st.button("👎 Not Helpful", key=f"fb_summary_no_{len(st.session_state.messages['summary'])}"):
                        st.info("We appreciate your input! Please let us know how we can improve.")

            except Exception as e:
                assistant_response = (
                    "❌ Sorry, there was an error processing your request. "
                    "Please try again in a few seconds.\n\n"
                    f"Error: {str(e)}"
                )
                response_placeholder.markdown(assistant_response)

        # Add assistant response to messages
        st.session_state.messages["summary"].append({"role": "assistant", "content": assistant_response})
