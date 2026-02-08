import streamlit as st
from utils.gemini_helper import generate_response
from core.ai_utils import get_visuals_instruction

def extract_key_points(text: str, difficulty: str = "Medium") -> str:
    """
    Extract key points from text based on difficulty level.
    Returns bullet-formatted output.
    """
    # Short-text guard
    clean_text = (text or "").strip()
    if len(clean_text) < 50:
        return (
            "⚠️ The provided text is too short. "
            "Please provide more content to extract meaningful key points."
        )

    visuals_block = ""
    if st.session_state.get("include_visuals", True):
        visuals_block = "\n" + get_visuals_instruction()

    difficulty_instructions = {
        "Easy": "Focus on the most basic and fundamental concepts. Use simple language.",
        "Medium": "Balance between fundamental and advanced concepts. Use clear explanations.",
        "Hard": "Include advanced concepts and nuanced details. Use technical terminology."
    }

    prompt = f"""
You are Study Buddy, an AI-powered key points extractor.

Extract the most important key points from the provided content.
Difficulty Level: {difficulty}
{difficulty_instructions.get(difficulty, difficulty_instructions["Medium"])}

Instructions:
- Extract 5-10 key points depending on content length
- Format as bullet points (use - or •)
- Each point should be concise but complete
- Prioritize exam-relevant information
- Include important definitions, formulas, or concepts
- Group related points under subheadings if applicable{visuals_block}

Content:
{text}
"""
    return generate_response(prompt.strip())
