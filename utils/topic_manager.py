import streamlit as st
import re

def extract_topic_from_text(text: str, max_length: int = 60) -> str:
    """
    Extract a topic from user text.
    Returns the first sentence or meaningful phrase.
    """
    if not text or not text.strip():
        return ""

    text = text.strip()

    # Remove common question words at the start
    text = re.sub(r'^(what is|explain|tell me about|describe|how does|why is|define)\s+', '', text, flags=re.IGNORECASE)

    # Get first sentence or up to max_length
    first_sentence = text.split('.')[0].split('?')[0].split('\n')[0]

    # Clean up
    topic = first_sentence[:max_length].strip()

    # Capitalize first letter
    if topic:
        topic = topic[0].upper() + topic[1:]

    return topic

def update_current_topic(topic: str):
    """Update the current topic in session state."""
    if topic and topic.strip():
        st.session_state.current_topic = topic.strip()

def get_current_topic() -> str:
    """Get the current topic from session state."""
    return st.session_state.get("current_topic", "")

def clear_current_topic():
    """Clear the current topic."""
    st.session_state.current_topic = ""
