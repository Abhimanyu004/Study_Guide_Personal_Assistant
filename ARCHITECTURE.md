# SGPA Application Architecture

## Application Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                          main.py                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │ Session State Initialization                              │  │
│  │ - difficulty_level, input_method                          │  │
│  │ - quiz_state, flashcard_state, quiz_history               │  │
│  │ - messages (dict for per-tab chat)                        │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    sidebar_ui()                           │  │
│  │  ⚙️ Configuration                                         │  │
│  │    - Input Method (Text/PDF)                              │  │
│  │    - Learning Level (Easy/Medium/Hard)                    │  │
│  │  📊 Visuals Toggle                                        │  │
│  │  🔄 Session Management (New Chat)                         │  │
│  │  📈 Quick Stats (from quiz_history)                       │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              Horizontal Tab Navigation                    │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                               │
                ┌──────────────┼──────────────┐
                │              │              │
        ┌───────▼────┐  ┌──────▼─────┐  ┌────▼──────┐
        │ 💡 Explain │  │ 📰 Summary │  │ 🧩 Quiz   │
        └───────┬────┘  └──────┬─────┘  └────┬──────┘
                │              │              │
        ┌───────▼────┐  ┌──────▼─────┐  ┌────▼──────┐
        │🃏Flashcards│  │🔑Key Points│  │📊 Progress│
        └────────────┘  └────────────┘  └───────────┘
```

## Tab Components Architecture

### 1. Explain Tab (`tab_explain.py`)
```
┌─────────────────────────────────────────┐
│ render_explain_tab()                     │
├─────────────────────────────────────────┤
│ • Chat interface                         │
│ • Per-tab message history                │
│ • PDF upload support (if enabled)        │
│ • Calls: explain_concept()               │
│ • Logs usage with difficulty             │
└─────────────────────────────────────────┘
                   │
                   ▼
        ┌──────────────────┐
        │ core/explainer.py│
        │ explain_concept()│
        └──────────────────┘
```

### 2. Summary Tab (`tab_summary.py`)
```
┌─────────────────────────────────────────┐
│ render_summary_tab()                     │
├─────────────────────────────────────────┤
│ • Chat interface                         │
│ • Per-tab message history                │
│ • PDF upload support                     │
│ • Follow-up question detection           │
│ • Calls: summarize_text()                │
│ • Logs usage with difficulty             │
└─────────────────────────────────────────┘
                   │
                   ▼
        ┌───────────────────┐
        │core/summarizer.py │
        │ summarize_text()  │
        └───────────────────┘
```

### 3. Quiz Tab (`tab_quiz.py`)
```
┌─────────────────────────────────────────┐
│ render_quiz_tab()                        │
├─────────────────────────────────────────┤
│ • Form-based quiz generation             │
│ • MCQ with radio buttons                 │
│ • Real-time feedback (✅/❌)             │
│ • Explanation display                    │
│ • Score calculation                      │
│ • Save to history                        │
└─────────────────────────────────────────┘
         │                      │
         ▼                      ▼
┌──────────────────┐  ┌─────────────────────┐
│ core/quizzer.py  │  │utils/quiz_storage.py│
│generate_inter... │  │ save_quiz_result()  │
└──────────────────┘  │ load_quiz_history() │
                      └─────────────────────┘
                                │
                                ▼
                      ┌─────────────────────┐
                      │logs/quiz_history.json│
                      └─────────────────────┘
```

### 4. Flashcards Tab (`tab_flashcards.py`)
```
┌─────────────────────────────────────────┐
│ render_flashcards_tab()                  │
├─────────────────────────────────────────┤
│ • Topic input form                       │
│ • Number slider (1-10)                   │
│ • Interactive card display               │
│ • Show/Hide Answer toggle                │
│ • Stores in flashcard_state              │
└─────────────────────────────────────────┘
                   │
                   ▼
        ┌────────────────────┐
        │core/flashcards.py  │
        │generate_flashcards()│
        └────────────────────┘
```

### 5. Key Points Tab (`tab_keypoints.py`)
```
┌─────────────────────────────────────────┐
│ render_keypoints_tab()                   │
├─────────────────────────────────────────┤
│ • Text area input OR PDF upload          │
│ • Extract button                         │
│ • Bullet-formatted output                │
│ • Difficulty-based extraction            │
└─────────────────────────────────────────┘
                   │
                   ▼
        ┌───────────────────┐
        │ core/keypoints.py │
        │extract_key_points()│
        └───────────────────┘
```

### 6. Progress Tab (`tab_progress.py`)
```
┌─────────────────────────────────────────┐
│ render_progress_tab()                    │
├─────────────────────────────────────────┤
│ • Colorful metric cards                  │
│   - Total Quizzes                        │
│   - Average Score                        │
│   - Best Performance                     │
│   - Score Range                          │
│ • Line chart: Performance Over Time      │
│ • Bar chart: Performance by Difficulty   │
│ • Recent quiz history table              │
│ • Insights section                       │
└─────────────────────────────────────────┘
                   │
                   ▼
        ┌─────────────────────┐
        │utils/quiz_storage.py│
        │ load_quiz_history() │
        │ get_quiz_stats()    │
        └─────────────────────┘
```

## Data Flow

### Session State Variables
```
st.session_state = {
    "difficulty_level": "Medium",           # Easy/Medium/Hard
    "input_method": "Text Input",           # Text Input/PDF Upload
    "quiz_state": {                         # Current quiz data
        "topic": str,
        "questions": [...],
        "user_answers": {},
        "submitted": set(),
        "score": int,
        "total": int,
        "difficulty": str,
        "timestamp": str
    },
    "flashcard_state": {                    # Current flashcard data
        "topic": str,
        "flashcards": [...],
        "difficulty": str
    },
    "quiz_history": [...],                  # List of completed quizzes
    "messages": {                           # Per-tab chat histories
        "explain": [...],
        "summary": [...]
    },
    "pdf_content": str,                     # Uploaded PDF text
    "user_focus": str,                      # PDF focus area
    "include_visuals": bool                 # Visual toggle
}
```

### Quiz History Format
```json
{
    "timestamp": "2026-02-05T15:30:00",
    "topic": "Database Normalization",
    "difficulty": "Medium",
    "score": 4,
    "total": 5,
    "score_percent": 80.0
}
```

### Usage Log Format (CSV)
```
timestamp_ist, session_id, mode, sub_mode, topic, had_pdf,
prompt_chars, response_chars, visuals_enabled, visuals_detected,
visuals_used, difficulty
```

## Core Logic Integration

```
┌────────────────────────────────────────────────────────────┐
│                      Core Modules                           │
├────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │explainer.py  │  │summarizer.py │  │ quizzer.py   │    │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘    │
│         │                  │                  │             │
│  ┌──────▼───────┐  ┌──────▼───────┐  ┌──────▼───────┐    │
│  │flashcards.py │  │keypoints.py  │  │              │    │
│  └──────┬───────┘  └──────┬───────┘  └──────────────┘    │
│         │                  │                               │
│         └──────────┬───────┘                               │
│                    ▼                                        │
│         ┌──────────────────┐                               │
│         │ ai_utils.py      │                               │
│         │get_visuals_...() │                               │
│         └─────────┬────────┘                               │
│                   ▼                                         │
│         ┌──────────────────┐                               │
│         │gemini_helper.py  │                               │
│         │generate_response()│                              │
│         └──────────────────┘                               │
└────────────────────────────────────────────────────────────┘
```

## Utility Modules

```
┌────────────────────────────────────────────────────────────┐
│                     Utils Modules                           │
├────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────────┐        ┌──────────────────┐         │
│  │ logger.py        │        │quiz_storage.py   │         │
│  │ log_usage()      │        │ load_quiz_...()  │         │
│  │                  │        │ save_quiz_...()  │         │
│  │ - CSV logging    │        │ get_quiz_stats() │         │
│  │ - Visual detect  │        │                  │         │
│  │ - Topic extract  │        │ - JSON storage   │         │
│  │ - Difficulty     │        │ - Atomic writes  │         │
│  └─────────┬────────┘        └────────┬─────────┘         │
│            │                           │                    │
│            ▼                           ▼                    │
│  ┌───────────────┐          ┌──────────────────┐          │
│  │logs/usage_...│          │logs/quiz_history │          │
│  │     .csv      │          │      .json       │          │
│  └───────────────┘          └──────────────────┘          │
└────────────────────────────────────────────────────────────┘
```

## Key Features by Tab

| Tab | Input | Output | State |
|-----|-------|--------|-------|
| 💡 Explain | Text/PDF + Questions | Chat-based explanations | messages["explain"] |
| 📰 Summary | Text/PDF + Instructions | Chat-based summaries | messages["summary"] |
| 🧩 Quiz | Topic + Count | Interactive MCQ quiz | quiz_state |
| 🃏 Flashcards | Topic + Count | Flip cards (Q&A) | flashcard_state |
| 🔑 Key Points | Text/PDF | Bullet points | None (one-shot) |
| 📊 Progress | Quiz history | Charts & metrics | quiz_history |

## Color Scheme

- **Primary Color**: #E74C3C (Coral Red)
- **Background**: #061611 (Deep Forest Black)
- **Secondary Background**: #112B23 (Dark Pine)
- **Text**: #ECFDF5 (Mint-white)

## Dependencies

- `streamlit` - Web framework
- `google-generativeai` - LLM integration
- `python-dotenv` - Environment variables
- `PyPDF2` - PDF processing
- `plotly` - Interactive charts (NEW)

## Backward Compatibility

### Maintained
- ✅ PDF upload functionality
- ✅ Visual toggle feature
- ✅ Usage logging to CSV
- ✅ Explainer core logic
- ✅ Summarizer core logic

### Changed
- ❌ Mode selection (sidebar → tabs)
- ❌ Quizzer modes (3 modes → 1 interactive)
- ❌ Chat history (single → per-tab)

## Performance Considerations

1. **Session State**: All data stored in Streamlit session state (memory)
2. **Quiz History**: JSON file with atomic writes
3. **Usage Logs**: Append-only CSV file
4. **LLM Calls**: One per user interaction (no caching yet)
5. **Charts**: Plotly renders client-side

## Security Considerations

1. **API Keys**: Stored in `.env` file (not committed)
2. **File Storage**: Local filesystem only
3. **User Data**: No authentication, data stored locally
4. **Input Validation**: Basic validation on user inputs
