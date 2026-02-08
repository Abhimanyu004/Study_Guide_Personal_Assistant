import streamlit as st
import json
import re
from utils.gemini_helper import generate_response
from core.ai_utils import get_visuals_instruction

def generate_flashcards(topic: str, num_cards: int, difficulty: str = "Medium") -> list:
    """
    Generate flashcards for a given topic.
    Returns a list of dictionaries with 'question' and 'answer' keys.
    """
    visuals_block = ""
    if st.session_state.get("include_visuals", True):
        visuals_block = "\n" + get_visuals_instruction()

    difficulty_instructions = {
        "Easy": "Focus on basic definitions and fundamental concepts.",
        "Medium": "Balance between basic and intermediate concepts with some applications.",
        "Hard": "Include advanced concepts, complex scenarios, and in-depth technical details."
    }

    prompt = f"""
You are Study Buddy, an AI-powered flashcard generator.

Generate exactly {num_cards} flashcards for the topic: "{topic}"
Difficulty Level: {difficulty}
{difficulty_instructions.get(difficulty, difficulty_instructions["Medium"])}

Instructions:
- Each flashcard should have a clear question and a concise answer
- Questions should test understanding, not just memorization
- Answers should be informative but brief (2-4 sentences max)
- Cover different aspects of the topic
- Use proper formatting{visuals_block}

Return the flashcards as a valid JSON array in this exact format:
[
  {{"question": "Question text here?", "answer": "Answer text here."}},
  {{"question": "Another question?", "answer": "Another answer."}}
]

IMPORTANT: Return ONLY the JSON array, no other text before or after.
"""

    response = generate_response(prompt.strip())

    # Extract JSON from response
    try:
        # Try to find JSON array in response
        json_match = re.search(r'\[.*\]', response, re.DOTALL)
        if json_match:
            json_str = json_match.group(0)
            flashcards = json.loads(json_str)

            # Validate structure
            if isinstance(flashcards, list) and all(
                isinstance(card, dict) and "question" in card and "answer" in card
                for card in flashcards
            ):
                return flashcards[:num_cards]  # Ensure we don't exceed requested number

        # If JSON parsing fails, create flashcards from text
        return parse_flashcards_from_text(response, num_cards)

    except json.JSONDecodeError:
        return parse_flashcards_from_text(response, num_cards)

def parse_flashcards_from_text(text: str, num_cards: int) -> list:
    """
    Fallback parser for flashcards when JSON parsing fails.
    Attempts to extract Q&A pairs from formatted text.
    """
    flashcards = []

    # Try to find Q: and A: patterns
    qa_pattern = r'Q(?:uestion)?[:\s]+(.+?)\s*A(?:nswer)?[:\s]+(.+?)(?=Q(?:uestion)?[:\s]+|$)'
    matches = re.findall(qa_pattern, text, re.IGNORECASE | re.DOTALL)

    for question, answer in matches[:num_cards]:
        flashcards.append({
            "question": question.strip(),
            "answer": answer.strip()
        })

    # If no matches found, create generic error cards
    if not flashcards:
        flashcards = [{
            "question": "Error generating flashcards",
            "answer": "Please try again with a different topic or adjust your settings."
        }]

    return flashcards
