import json
import os
from datetime import datetime
from pathlib import Path

QUIZ_HISTORY_FILE = "logs/quiz_history.json"

def ensure_quiz_file_exists():
    """Ensure the quiz history file and directory exist."""
    Path(QUIZ_HISTORY_FILE).parent.mkdir(parents=True, exist_ok=True)
    if not os.path.exists(QUIZ_HISTORY_FILE):
        with open(QUIZ_HISTORY_FILE, 'w') as f:
            json.dump([], f)

def load_quiz_history():
    """Load quiz history from JSON file."""
    ensure_quiz_file_exists()
    try:
        with open(QUIZ_HISTORY_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_quiz_result(quiz_result: dict):
    """
    Append a quiz result to the history file.

    Expected quiz_result format:
    {
        "timestamp": "2026-02-05T15:30:00",
        "topic": "Database Normalization",
        "difficulty": "Medium",
        "score": 4,
        "total": 5,
        "score_percent": 80.0
    }
    """
    ensure_quiz_file_exists()

    # Add timestamp if not provided
    if "timestamp" not in quiz_result:
        quiz_result["timestamp"] = datetime.now().isoformat()

    # Calculate score_percent if not provided
    if "score_percent" not in quiz_result and "score" in quiz_result and "total" in quiz_result:
        quiz_result["score_percent"] = (quiz_result["score"] / quiz_result["total"] * 100) if quiz_result["total"] > 0 else 0

    # Load existing history
    history = load_quiz_history()

    # Append new result
    history.append(quiz_result)

    # Save back to file with atomic write
    temp_file = QUIZ_HISTORY_FILE + ".tmp"
    try:
        with open(temp_file, 'w') as f:
            json.dump(history, f, indent=2)

        # Atomic rename
        os.replace(temp_file, QUIZ_HISTORY_FILE)
    except Exception as e:
        # Clean up temp file if exists
        if os.path.exists(temp_file):
            os.remove(temp_file)
        raise e

def get_quiz_stats():
    """
    Get statistics from quiz history.

    Returns:
    {
        "total_quizzes": int,
        "average_score": float,
        "best_score": float,
        "score_range": (min, max)
    }
    """
    history = load_quiz_history()

    if not history:
        return {
            "total_quizzes": 0,
            "average_score": 0,
            "best_score": 0,
            "score_range": (0, 0)
        }

    scores = [q.get("score_percent", 0) for q in history]

    return {
        "total_quizzes": len(history),
        "average_score": sum(scores) / len(scores) if scores else 0,
        "best_score": max(scores) if scores else 0,
        "score_range": (min(scores) if scores else 0, max(scores) if scores else 0)
    }
