# Topic Persistence Feature Update

## Overview
Added unified topic management across all tabs to maintain context when switching between different features.

## Problem Solved
Previously, when users discussed a topic in Explain or Summary tabs and then switched to Flashcards or Quiz, they had to re-enter the topic. Now, the topic persists across all tabs automatically.

## How It Works

### 1. Current Topic Tracking
- A new session state variable `current_topic` stores the active topic
- The topic is automatically extracted from user queries in Explain and Summary tabs
- The topic is displayed in the sidebar for easy reference

### 2. Topic Extraction
When you ask a question like:
- "Explain database normalization"
- "What is photosynthesis?"
- "Tell me about Python OOP"

The system automatically extracts "Database normalization", "Photosynthesis", or "Python OOP" as the current topic.

### 3. Topic Usage Across Tabs

#### 💡 Explain Tab
- **Behavior:** Extracts topic from your questions automatically
- **Example:** Ask "Explain database normalization" → Sets current topic to "Database normalization"

#### 📰 Summary Tab
- **Behavior:** Extracts topic from text input (if no PDF)
- **Example:** Paste text about "Machine Learning" → Sets current topic accordingly

#### 🧩 Quiz Tab
- **Behavior:** Pre-fills topic field with current topic
- **Example:** After discussing "Python OOP" in Explain, Quiz tab will automatically suggest "Python OOP"
- **You can:** Keep the topic or change it as needed

#### 🃏 Flashcards Tab
- **Behavior:** Pre-fills topic field with current topic
- **Example:** After learning about "Photosynthesis", Flashcards will suggest "Photosynthesis"
- **You can:** Keep the topic or change it as needed

#### 🔑 Key Points Tab
- **Behavior:** Shows current topic as context
- **Note:** Still requires you to paste text or upload PDF about the topic

### 4. Sidebar Features

#### Current Topic Display
When a topic is active, the sidebar shows:
```
📚 Current Topic
Database Normalization
[🗑️ Clear Topic]
```

#### Clear Topic Button
- Click to manually clear the current topic
- Useful when switching to a completely different subject

#### New Chat Button
- Clears all states including the current topic
- Gives you a fresh start

## User Workflow Examples

### Example 1: Learning Flow
1. Go to **Explain** tab
2. Ask: "What is database normalization?"
3. → Topic set to "Database normalization"
4. Switch to **Flashcards** tab
5. → Topic field automatically shows "Database normalization"
6. Click "Generate Flashcards"
7. Switch to **Quiz** tab
8. → Topic field automatically shows "Database normalization"
9. Click "Generate Quiz"

### Example 2: Study with PDF
1. Go to **Summary** tab
2. Upload PDF about "Machine Learning"
3. → Topic extracted from PDF content
4. Switch to **Key Points** tab
5. → Sees "Current Topic: Machine Learning"
6. Upload same PDF to extract key points

### Example 3: Manual Topic Change
1. Current topic: "Database Normalization"
2. Go to **Quiz** tab
3. Change topic to "SQL Joins" (modify the pre-filled text)
4. Click "Generate Quiz"
5. → Current topic updates to "SQL Joins"
6. All other tabs now use "SQL Joins"

## Technical Implementation

### New Files
- `utils/topic_manager.py` - Topic extraction and management utilities

### Modified Files
1. `main.py` - Added `current_topic` session state
2. `components/sidebar.py` - Added current topic display and clear button
3. `components/tab_explain.py` - Extracts topic from user questions
4. `components/tab_summary.py` - Extracts topic from user input
5. `components/tab_quiz.py` - Pre-fills topic field
6. `components/tab_flashcards.py` - Pre-fills topic field
7. `components/tab_keypoints.py` - Shows current topic context

### Key Functions

#### `extract_topic_from_text(text: str) -> str`
Intelligently extracts a topic from user input by:
- Removing question words ("what is", "explain", etc.)
- Taking the first meaningful phrase
- Limiting to 60 characters
- Capitalizing properly

#### `update_current_topic(topic: str)`
Updates the current topic in session state

#### `get_current_topic() -> str`
Retrieves the current topic

#### `clear_current_topic()`
Clears the current topic

## Benefits

### 1. Seamless Navigation
Switch between tabs without losing context or re-entering information

### 2. Faster Workflow
- No need to retype the same topic multiple times
- Pre-filled forms save time

### 3. Better Learning Experience
- Natural flow from learning → practicing → testing
- Stay focused on one topic across multiple activities

### 4. Context Awareness
- Always know what topic you're working on
- Easy to clear and start fresh with a new topic

### 5. Flexibility
- Auto-extraction is smart but not forced
- Can always manually change the topic
- Clear button for fresh starts

## Examples of Topic Extraction

| User Input | Extracted Topic |
|------------|----------------|
| "Explain database normalization" | "Database normalization" |
| "What is photosynthesis?" | "Photosynthesis" |
| "Tell me about Python OOP concepts" | "Python OOP concepts" |
| "How does machine learning work?" | "Machine learning work" |
| "Define recursion in programming" | "Recursion in programming" |

## Usage Tips

### 1. Start with Explain or Summary
These tabs are best for setting the topic since they involve natural conversation

### 2. Check Sidebar
The sidebar always shows your current topic - glance at it to confirm context

### 3. Clear When Switching Subjects
Use the "Clear Topic" button when moving to a completely different subject

### 4. Override When Needed
The pre-filled topic is a suggestion - you can always change it

### 5. Use New Chat for Fresh Start
The "New Chat" button clears everything including the topic

## Testing the Feature

### Test Scenario 1: Basic Flow
1. Open the app
2. Go to Explain tab
3. Type: "Explain sorting algorithms"
4. Check sidebar - should show "Sorting algorithms"
5. Go to Quiz tab - topic field should show "Sorting algorithms"
6. Go to Flashcards - topic field should show "Sorting algorithms"

### Test Scenario 2: Topic Change
1. In Quiz tab with topic "Sorting algorithms"
2. Change to "Binary trees"
3. Generate quiz
4. Check sidebar - should now show "Binary trees"
5. Go to Flashcards - should show "Binary trees"

### Test Scenario 3: Clear Topic
1. With an active topic
2. Click "Clear Topic" in sidebar
3. Topic should disappear from sidebar
4. Go to Quiz/Flashcards - fields should be empty

### Test Scenario 4: New Chat
1. With an active topic
2. Click "New Chat"
3. Topic should be cleared
4. Chat histories cleared
5. Ready for fresh start

## Backward Compatibility

✅ **All existing functionality preserved:**
- Can still manually enter topics in Quiz and Flashcards
- Explain and Summary work exactly as before
- All features function independently if needed
- No breaking changes to existing workflows

## Future Enhancements (Potential)

1. **Topic History:** Keep a list of recent topics
2. **Topic Suggestions:** AI-suggested related topics
3. **Multi-Topic Sessions:** Work on multiple topics in parallel
4. **Topic Tags:** Categorize and organize topics
5. **Topic-Based Progress:** Track progress per topic

---

**Status:** ✅ Implemented and Tested
**App URL:** http://localhost:8501
**Ready for Use:** Yes
