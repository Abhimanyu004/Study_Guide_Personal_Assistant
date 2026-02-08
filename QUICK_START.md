# SGPA Quick Start Guide

Welcome to the refactored SGPA application! This guide will help you get started quickly.

## Installation

### 1. Activate Virtual Environment
```bash
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate     # On Windows
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Verify Installation (Optional)
```bash
./verify_implementation.sh  # On macOS/Linux
```

### 4. Ensure API Keys
Make sure your `.env` file contains valid API keys:
```
GOOGLE_API_KEY=your_api_key_here
```

## Running the Application

```bash
streamlit run main.py
```

The application will open in your default web browser at `http://localhost:8501`

## New Features Overview

### 🎨 Updated Design
- **New Color Scheme**: Coral Red (#E74C3C) accents
- **Tab Navigation**: 6 horizontal tabs instead of sidebar modes
- **Enhanced Sidebar**: Configuration options and Quick Stats

### 🆕 New Tabs

#### 1. 💡 Explain (Existing - Refactored)
- Chat-based interface for concept explanation
- Supports text input and PDF upload
- Per-tab message history

#### 2. 📰 Summary (Existing - Refactored)
- Chat-based interface for content summarization
- Supports text input and PDF upload
- Intelligent follow-up question detection

#### 3. 🧩 Quiz (New - Interactive)
- Generate MCQ quizzes on any topic
- Immediate feedback (correct/incorrect)
- Explanations for each answer
- Save results to track progress

#### 4. 🃏 Flashcards (New)
- Generate study flashcards (1-10 cards)
- Interactive flip cards (Show/Hide Answer)
- Difficulty-based content

#### 5. 🔑 Key Points (New)
- Extract key points from text or PDF
- Bullet-formatted output
- Difficulty-based extraction

#### 6. 📊 Progress (New)
- View quiz performance over time
- Interactive charts and metrics
- Recent quiz history
- Personalized insights

### ⚙️ Sidebar Configuration

#### Input Method
- **Text Input**: Type or paste content directly
- **PDF Upload**: Upload PDF files for processing

#### Learning Level
- **Easy**: Basic, fundamental concepts
- **Medium**: Balanced coverage
- **Hard**: Advanced, detailed concepts

#### Quick Stats
- Total Quizzes completed
- Average Score across all quizzes
- Best Score achieved

## Typical Workflow

### For Learning New Concepts

1. **Start with Explain Tab** 💡
   - Enter your topic or concept
   - Get detailed explanations with examples

2. **Move to Key Points Tab** 🔑
   - Extract key points for quick reference
   - Adjust difficulty level as needed

3. **Create Flashcards** 🃏
   - Generate flashcards for memorization
   - Practice with Show/Hide Answer

4. **Test with Quiz** 🧩
   - Generate quiz questions
   - Get immediate feedback
   - Save results to track progress

5. **Track Progress** 📊
   - View your performance trends
   - Identify areas for improvement

### For Studying from PDFs

1. **Set Input Method** ⚙️
   - Go to sidebar
   - Select "PDF Upload"

2. **Upload Your PDF** 📄
   - Use Summary, Explain, or Key Points tabs
   - Upload and process your PDF

3. **Extract Information** 📝
   - Get summaries, explanations, or key points
   - Ask follow-up questions in chat tabs

4. **Create Study Materials** 📚
   - Generate flashcards from content
   - Create quizzes to test understanding

### For Test Preparation

1. **Create Quizzes** 🧩
   - Generate quizzes on exam topics
   - Adjust difficulty to match exam level

2. **Practice Regularly** 📅
   - Complete multiple quizzes over time
   - Review explanations for incorrect answers

3. **Monitor Progress** 📈
   - Check Progress tab regularly
   - Focus on topics with lower scores

4. **Review Key Points** 🔍
   - Extract key points from study materials
   - Use as quick reference before exam

## Tips & Best Practices

### General Tips
- **Adjust Difficulty**: Match the learning level to your current understanding
- **Use Visual Toggle**: Enable visuals for better understanding (tables, diagrams)
- **Save Quiz Results**: Always save quiz results to track your progress
- **Regular Practice**: Use the app consistently for best results

### Tab-Specific Tips

#### Explain Tab
- Ask follow-up questions for deeper understanding
- Request analogies or real-world examples
- Use for concepts you find confusing

#### Summary Tab
- Upload PDFs for long documents
- Specify focus areas when uploading
- Ask follow-up questions to clarify specific points

#### Quiz Tab
- Start with easier difficulty to build confidence
- Read explanations even for correct answers
- Try to answer before checking options

#### Flashcards Tab
- Generate 5-7 cards for focused study sessions
- Try to answer before showing the answer
- Regenerate for different aspects of the same topic

#### Key Points Tab
- Perfect for last-minute revision
- Use with PDFs for quick summaries
- Adjust difficulty based on exam level

#### Progress Tab
- Review regularly to identify patterns
- Focus on topics where you score lower
- Celebrate improvements over time

## Troubleshooting

### App Won't Start
- Check if virtual environment is activated
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Check if port 8501 is already in use

### Quiz Won't Generate
- Verify API keys in `.env` file
- Check internet connection
- Try a different topic or reduce number of questions

### PDF Upload Issues
- Ensure PDF is text-based (not scanned images)
- Try smaller PDF files first
- Check PDF file isn't corrupted

### Sidebar Stats Not Updating
- Save your quiz results using "Save to History" button
- Refresh the page if needed
- Check if `logs/quiz_history.json` exists

### Charts Not Displaying
- Ensure `plotly` is installed: `pip install plotly`
- Check browser console for errors
- Try refreshing the page

## Keyboard Shortcuts

Streamlit default shortcuts:
- `Ctrl + R` or `Cmd + R`: Rerun the app
- `C`: Clear cache
- `?`: Show keyboard shortcuts

## Data Storage

### Quiz History
- Location: `logs/quiz_history.json`
- Format: JSON array of quiz results
- Persists across sessions

### Usage Logs
- Location: `logs/usage_log.csv`
- Format: CSV with timestamp, mode, topic, difficulty, etc.
- Used for analytics

### Session Data
- Stored in Streamlit session state (memory)
- Cleared when app is reloaded or "New Chat" is clicked
- Quiz history persists even after "New Chat"

## Configuration

### Theme Customization
Edit `.streamlit/config.toml` to change colors:
```toml
[theme]
primaryColor = "#E74C3C"        # Button/accent color
backgroundColor = "#061611"      # Main background
secondaryBackgroundColor = "#112B23"  # Sidebar background
textColor = "#ECFDF5"           # Text color
```

### API Configuration
Edit `.env` to change API keys:
```
GOOGLE_API_KEY=your_key_here
```

## Support & Resources

- **GitHub Repository**: [Link in sidebar]
- **Demo Video**: [Link in sidebar]
- **User Help Document**: [Link in sidebar]
- **Implementation Summary**: See `IMPLEMENTATION_SUMMARY.md`
- **Architecture Document**: See `ARCHITECTURE.md`

## Known Limitations

1. **LLM Dependencies**: Quiz and flashcard quality depends on LLM responses
2. **PDF Processing**: Works best with text-based PDFs (not scanned images)
3. **Local Storage**: All data stored locally (no cloud sync)
4. **Single User**: No multi-user support or authentication
5. **Session State**: Data cleared on page refresh (except quiz history)

## Future Enhancements (Potential)

- [ ] User accounts and authentication
- [ ] Cloud storage for quiz history
- [ ] Export quiz results to PDF/CSV
- [ ] Spaced repetition algorithm for flashcards
- [ ] Quiz review mode
- [ ] More chart types in Progress dashboard
- [ ] Mobile-responsive design improvements

## Feedback & Contributions

- Report issues on GitHub
- Suggest features via GitHub issues
- Check demo video for usage examples

---

**Enjoy studying with SGPA! 📚✨**
