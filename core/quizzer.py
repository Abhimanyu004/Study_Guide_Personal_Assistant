import streamlit as st
import json
import re
from utils.gemini_helper import generate_response
from core.ai_utils import get_visuals_instruction

def generate_questions(text: str, previous_context: str = "") -> str:
    """
    Generate a quiz. Show hints if helpful. Answers listed at end as an answer key.
    Optionally includes instructions for a summary table if enabled in sidebar.
    """
    visuals_block = ""
    if st.session_state.get("include_visuals", True):
        visuals_block = (
            "\n- After the Answer Key, optionally add a small table with columns: "
            "[Subtopic | Difficulty | Key Concept]. Keep it compact (max 5-6 rows)."
        )
    
    prompt = f"""
You are Study Buddy, an academic quiz generator.

Context:
{previous_context}

Content/topic:
{text}

Instructions:
- Create a mix of questions: Multiple Choice (with options A-D, each on a separate line), True/False, Fill in the Blanks, Short Descriptive.
- List all questions in order. If useful, include a short hint with a question.
- Do NOT show the correct answer right after each question.
- Instead, after ALL questions, provide a numbered "Answer Key" listing each answer (e.g., "1. B", "2. True", "3. Photosynthesis", ...).
- Number every question and answer for clarity.
- Format so the student can attempt first, then check answers.{visuals_block}
"""
    return generate_response(prompt.strip())

def solve_questions(user_questions: str, previous_context: str = "", word_limit: int = 100) -> str:
    """
    Solve exam-style questions, using smart default word range with visual cues when needed.
    """
    prompt = f"""
You are Study Buddy, a question-solving AI.

Questions:
{user_questions}

Recent context:
{previous_context}

Instructions:
- For each question, decide what type it is (very short, short, long) and adapt your answer length:
  • Very short answer (objective, 0.5–1 mark): 25–40 words or 1–2 sentences.
  • Short answer (2–3 marks): 90–130 words, mention any diagrams/visuals if relevant.
  • Long answer (4–5 marks): 160–220 words, stepwise breakdowns/mention any diagrams if relevant.
- If user gives a word limit or mark value, follow it.
- Number all answers; use Markdown formatting (bold for questions/answers, bullet points, headings for diagrams).
"""
    return generate_response(prompt.strip())

def evaluate_answers(questions: str, user_answers: str, previous_context: str = "") -> str:
    """
    Evaluate user's answers; feedback, scores, and tips.
    Optionally includes instructions for a compact evaluation table if enabled in sidebar.
    """
    visuals_block = ""
    if st.session_state.get("include_visuals", True):
        visuals_block = (
            "\n- After detailed feedback, optionally add a compact summary table with columns: "
            "[Q# | Marks | Score | Feedback]. Keep it brief."
        )

    prompt = f"""
You are Study Buddy, an answer evaluator.

Questions:
{questions}

User's Answers:
{user_answers}

Recent chat:
{previous_context}

Instructions:
- For each answer, indicate if it's correct/incorrect.
- Give specific suggestions for improvement, point out missing facts/examples if relevant.
- Assign a score out of the maximum possible (e.g., 1 mark, 3 marks, etc.)—be detailed.
- Summarize overall strengths and improvement areas.
- Use numbered feedback, concise language.{visuals_block}
"""
    return generate_response(prompt.strip())

def generate_interactive_quiz(topic: str, num_questions: int, difficulty: str = "Medium") -> list:
    """
    Generate an interactive quiz with MCQ questions for a given topic.
    Returns a list of question dictionaries.
    """
    difficulty_instructions = {
        "Easy": "Focus on basic definitions and fundamental concepts. Use straightforward questions.",
        "Medium": "Balance between basic and intermediate concepts. Include some application-based questions.",
        "Hard": "Include advanced concepts, complex scenarios, and challenging questions requiring deep understanding."
    }

    prompt = f"""
You are Study Buddy, an AI-powered quiz generator.

Generate exactly {num_questions} multiple-choice questions (MCQ) for the topic: "{topic}"
Difficulty Level: {difficulty}
{difficulty_instructions.get(difficulty, difficulty_instructions["Medium"])}

Instructions:
- Each question must have exactly 4 options (A, B, C, D)
- Only one option should be correct
- Include a brief explanation (2-3 sentences) for why the correct answer is right
- Questions should test understanding, not just memorization
- Cover different aspects of the topic

Return the quiz as a valid JSON array in this exact format:
[
  {{
    "question": "Question text here?",
    "type": "mcq",
    "options": ["Option A", "Option B", "Option C", "Option D"],
    "correct_answer": "Option B",
    "explanation": "Explanation of why this is correct."
  }}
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
            questions = json.loads(json_str)

            # Validate structure
            if isinstance(questions, list) and all(
                isinstance(q, dict) and
                "question" in q and
                "options" in q and
                "correct_answer" in q and
                "explanation" in q
                for q in questions
            ):
                return questions[:num_questions]  # Ensure we don't exceed requested number

        # If JSON parsing fails, return error
        return [{
            "question": "Error generating quiz questions",
            "type": "mcq",
            "options": ["Please try again", "Adjust settings", "Check topic", "Try different difficulty"],
            "correct_answer": "Please try again",
            "explanation": "There was an error parsing the quiz data. Please try generating the quiz again."
        }]

    except json.JSONDecodeError:
        return [{
            "question": "Error parsing quiz data",
            "type": "mcq",
            "options": ["Please try again", "Adjust settings", "Check topic", "Try different difficulty"],
            "correct_answer": "Please try again",
            "explanation": "There was an error parsing the quiz data. Please try generating the quiz again."
        }]