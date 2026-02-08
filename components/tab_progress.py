import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
from utils.quiz_storage import load_quiz_history, get_quiz_stats

def render_progress_tab():
    """Render the Progress dashboard with analytics and charts."""

    st.subheader("📊 Progress Dashboard")
    st.markdown("Track your learning progress and quiz performance!")

    # Load quiz history
    history = load_quiz_history()

    # Also load from session state and merge
    if "quiz_history" in st.session_state and st.session_state.quiz_history:
        # Merge with file history (avoid duplicates based on timestamp)
        existing_timestamps = {q.get("timestamp") for q in history}
        for quiz in st.session_state.quiz_history:
            if quiz.get("timestamp") not in existing_timestamps:
                history.append(quiz)

    if not history:
        st.info("📚 No quiz data yet! Complete some quizzes to see your progress here.")
        st.markdown("""
        ### Get Started:
        1. Go to the **Quiz** tab
        2. Generate and complete a quiz
        3. Save your results
        4. Come back here to see your progress!
        """)
        return

    # Get statistics
    stats = get_quiz_stats()

    # Metric cards with colors
    st.markdown("### 📈 Overview")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("""
        <div style='padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px; text-align: center;'>
            <h3 style='color: white; margin: 0;'>{}</h3>
            <p style='color: white; margin: 5px 0 0 0;'>Total Quizzes</p>
        </div>
        """.format(stats["total_quizzes"]), unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style='padding: 20px; background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); border-radius: 10px; text-align: center;'>
            <h3 style='color: white; margin: 0;'>{:.1f}%</h3>
            <p style='color: white; margin: 5px 0 0 0;'>Average Score</p>
        </div>
        """.format(stats["average_score"]), unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div style='padding: 20px; background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); border-radius: 10px; text-align: center;'>
            <h3 style='color: white; margin: 0;'>{:.1f}%</h3>
            <p style='color: white; margin: 5px 0 0 0;'>Best Performance</p>
        </div>
        """.format(stats["best_score"]), unsafe_allow_html=True)

    with col4:
        min_score, max_score = stats["score_range"]
        st.markdown("""
        <div style='padding: 20px; background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); border-radius: 10px; text-align: center;'>
            <h3 style='color: white; margin: 0;'>{:.0f}%-{:.0f}%</h3>
            <p style='color: white; margin: 5px 0 0 0;'>Score Range</p>
        </div>
        """.format(min_score, max_score), unsafe_allow_html=True)

    st.divider()

    # Performance Trend Line Chart
    st.markdown("### 📈 Performance Trend Over Time")

    # Prepare data for line chart
    dates = []
    scores = []
    topics = []

    for quiz in history:
        try:
            timestamp = quiz.get("timestamp", "")
            if timestamp:
                dt = datetime.fromisoformat(timestamp)
                dates.append(dt)
                scores.append(quiz.get("score_percent", 0))
                topics.append(quiz.get("topic", "Unknown"))
        except:
            continue

    if dates and scores:
        fig_line = go.Figure()
        fig_line.add_trace(go.Scatter(
            x=dates,
            y=scores,
            mode='lines+markers',
            name='Score',
            line=dict(color='#E74C3C', width=3),
            marker=dict(size=10, color='#E74C3C'),
            hovertemplate='<b>%{text}</b><br>Score: %{y:.1f}%<br>Date: %{x}<extra></extra>',
            text=topics
        ))

        fig_line.update_layout(
            xaxis_title="Date",
            yaxis_title="Score (%)",
            yaxis=dict(range=[0, 100]),
            hovermode='closest',
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#ECFDF5'),
            height=400
        )

        fig_line.update_xaxes(showgrid=True, gridwidth=1, gridcolor='rgba(128,128,128,0.2)')
        fig_line.update_yaxes(showgrid=True, gridwidth=1, gridcolor='rgba(128,128,128,0.2)')

        st.plotly_chart(fig_line, use_container_width=True)
    else:
        st.info("Not enough data to show trend chart.")

    st.divider()

    # Performance by Difficulty Bar Chart
    st.markdown("### 📊 Performance by Difficulty")

    difficulty_stats = {"Easy": [], "Medium": [], "Hard": []}
    for quiz in history:
        diff = quiz.get("difficulty", "Medium")
        score = quiz.get("score_percent", 0)
        if diff in difficulty_stats:
            difficulty_stats[diff].append(score)

    # Calculate averages
    diff_labels = []
    diff_scores = []
    diff_counts = []

    for diff in ["Easy", "Medium", "Hard"]:
        if difficulty_stats[diff]:
            diff_labels.append(diff)
            diff_scores.append(sum(difficulty_stats[diff]) / len(difficulty_stats[diff]))
            diff_counts.append(len(difficulty_stats[diff]))

    if diff_labels:
        fig_bar = go.Figure()
        fig_bar.add_trace(go.Bar(
            x=diff_labels,
            y=diff_scores,
            text=[f"{score:.1f}%<br>({count} quizzes)" for score, count in zip(diff_scores, diff_counts)],
            textposition='auto',
            marker=dict(
                color=diff_scores,
                colorscale='RdYlGn',
                showscale=False
            ),
            hovertemplate='<b>%{x}</b><br>Average Score: %{y:.1f}%<extra></extra>'
        ))

        fig_bar.update_layout(
            xaxis_title="Difficulty Level",
            yaxis_title="Average Score (%)",
            yaxis=dict(range=[0, 100]),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#ECFDF5'),
            height=400
        )

        fig_bar.update_xaxes(showgrid=False)
        fig_bar.update_yaxes(showgrid=True, gridwidth=1, gridcolor='rgba(128,128,128,0.2)')

        st.plotly_chart(fig_bar, use_container_width=True)
    else:
        st.info("Not enough data to show difficulty chart.")

    st.divider()

    # Recent Quiz History Table
    st.markdown("### 📝 Recent Quiz History")

    # Display last 10 quizzes
    recent_quizzes = sorted(history, key=lambda x: x.get("timestamp", ""), reverse=True)[:10]

    if recent_quizzes:
        # Create table data
        table_data = []
        for quiz in recent_quizzes:
            try:
                timestamp = quiz.get("timestamp", "")
                dt = datetime.fromisoformat(timestamp)
                date_str = dt.strftime("%Y-%m-%d %H:%M")
            except:
                date_str = "Unknown"

            score_percent = quiz.get("score_percent", 0)
            # Add emoji based on score
            if score_percent >= 80:
                grade_emoji = "🎉"
            elif score_percent >= 60:
                grade_emoji = "👍"
            else:
                grade_emoji = "📚"

            table_data.append({
                "Date": date_str,
                "Topic": quiz.get("topic", "Unknown"),
                "Difficulty": quiz.get("difficulty", "Medium"),
                "Score": f"{quiz.get('score', 0)}/{quiz.get('total', 0)}",
                "Percentage": f"{grade_emoji} {score_percent:.1f}%"
            })

        # Display as dataframe
        st.dataframe(
            table_data,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No quiz history available.")

    # Insights section
    st.divider()
    st.markdown("### 💡 Insights")

    col1, col2 = st.columns(2)

    with col1:
        if history:
            # Most common difficulty
            difficulty_counts = {}
            for quiz in history:
                diff = quiz.get("difficulty", "Medium")
                difficulty_counts[diff] = difficulty_counts.get(diff, 0) + 1

            most_common_diff = max(difficulty_counts, key=difficulty_counts.get)
            st.info(f"📌 You prefer **{most_common_diff}** difficulty level")

    with col2:
        if history and stats["average_score"] < 70:
            st.warning("💪 Keep practicing to improve your average score!")
        elif history and stats["average_score"] >= 80:
            st.success("🌟 Great job! You're doing excellent!")
        elif history:
            st.info("👍 You're making good progress!")
