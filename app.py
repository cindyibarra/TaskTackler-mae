import streamlit as st
import pandas as pd
import datetime
import time
from datetime import datetime, timedelta
import calendar

# Page configuration
st.set_page_config(
    page_title="Task Tackler",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Segoe+UI:wght@300;400;600;700&display=swap');
    
    /* Global Styles */
    .main .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
        max-width: 100%;
    }
    
    /* Sidebar Styles */
    .css-1d391kg {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .css-1lcbmhc .css-1d391kg {
        background: white;
        box-shadow: 0 0 25px rgba(0,0,0,0.1);
    }
    
    /* Custom Sidebar Content */
    .sidebar-content {
        padding: 25px 20px;
    }
    
    .logo-section {
        display: flex;
        align-items: center;
        gap: 15px;
        margin-bottom: 40px;
        padding: 0 10px;
    }
    
    .logo {
        width: 40px;
        height: 40px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
        font-size: 18px;
    }
    
    .app-title {
        font-size: 24px;
        font-weight: 700;
        color: #333;
        margin: 0;
    }
    
    .streak-card {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 30px;
    }
    
    .streak-label {
        font-size: 14px;
        opacity: 0.9;
        margin-bottom: 5px;
    }
    
    .streak-count {
        font-size: 32px;
        font-weight: 700;
        margin-bottom: 10px;
    }
    
    .streak-fire {
        font-size: 24px;
    }
    
    .nav-title {
        font-size: 12px;
        color: #6c757d;
        text-transform: uppercase;
        font-weight: 600;
        margin-bottom: 15px;
        padding: 0 10px;
    }
    
    /* Main Content Styles */
    .main-header {
        background: white;
        padding: 15px 30px;
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 25px;
    }
    
    .page-title {
        font-size: 28px;
        font-weight: 700;
        color: #333;
        margin: 0;
    }
    
    .user-profile {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 8px 15px;
        background: #f8f9fa;
        border-radius: 25px;
    }
    
    .user-avatar {
        width: 35px;
        height: 35px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
        font-size: 14px;
    }
    
    .user-name {
        font-weight: 600;
        color: #333;
    }
    
    /* Card Styles */
    .card {
        background: white;
        border-radius: 15px;
        padding: 25px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        margin-bottom: 25px;
    }
    
    .card-title {
        font-size: 20px;
        font-weight: 600;
        color: #333;
        margin-bottom: 20px;
        padding-bottom: 10px;
        border-bottom: 2px solid #f8f9fa;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    
    /* Dashboard Grid */
    .dashboard-grid {
        display: grid;
        grid-template-columns: 2fr 1fr;
        gap: 25px;
    }
    
    .left-column, .right-column {
        display: flex;
        flex-direction: column;
        gap: 25px;
    }
    
    /* Deadline Items */
    .deadline-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 15px 0;
        border-bottom: 1px solid #e9ecef;
    }
    
    .deadline-item:last-child {
        border-bottom: none;
    }
    
    .deadline-info {
        display: flex;
        flex-direction: column;
        gap: 5px;
    }
    
    .deadline-subject {
        font-weight: 600;
        color: #333;
    }
    
    .deadline-date {
        font-size: 14px;
        color: #6c757d;
    }
    
    .deadline-badge {
        background: #ff6b6b;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    /* Study History Table */
    .study-table {
        width: 100%;
        border-collapse: collapse;
    }
    
    .study-table th, .study-table td {
        padding: 12px 15px;
        text-align: left;
        border-bottom: 1px solid #e9ecef;
    }
    
    .study-table th {
        background: #f8f9fa;
        font-weight: 600;
        color: #495057;
    }
    
    .study-table tr:hover {
        background: #f8f9fa;
    }
    
    .hours-badge {
        background: #667eea;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    /* Weekly Study Hours */
    .week-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 10px;
        margin-top: 15px;
    }
    
    .day-cell {
        background: #f8f9fa;
        padding: 15px 10px;
        border-radius: 10px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .day-cell:hover {
        background: #667eea;
        color: white;
    }
    
    .day-label {
        font-size: 12px;
        color: #6c757d;
        margin-bottom: 5px;
    }
    
    .hours {
        font-size: 16px;
        font-weight: 600;
        color: #333;
    }
    
    /* Calendar Styles */
    .calendar-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 15px;
    }
    
    .calendar-month {
        font-weight: 600;
        color: #333;
        font-size: 18px;
    }
    
    .calendar-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 8px;
        margin-bottom: 20px;
    }
    
    .calendar-day {
        padding: 15px 5px;
        text-align: center;
        border-radius: 8px;
        font-size: 14px;
        transition: all 0.3s ease;
        min-height: 60px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-direction: column;
    }
    
    .calendar-day.header {
        font-weight: 600;
        background: #f8f9fa;
        font-size: 12px;
        color: #6c757d;
        min-height: auto;
        padding: 10px 5px;
    }
    
    .calendar-day.today {
        background: #667eea;
        color: white;
        font-weight: bold;
    }
    
    .calendar-day.other-month {
        color: #ccc;
    }
    
    .calendar-day:not(.header):not(.other-month):hover {
        background: #e9ecef;
        cursor: pointer;
    }
    
    /* Schedule Items */
    .schedule-item {
        display: flex;
        align-items: center;
        gap: 15px;
        padding: 12px 0;
        border-bottom: 1px solid #e9ecef;
    }
    
    .schedule-item:last-child {
        border-bottom: none;
    }
    
    .schedule-time {
        font-weight: 600;
        color: #333;
        min-width: 80px;
        font-size: 14px;
    }
    
    .schedule-task {
        color: #495057;
        font-size: 14px;
    }
    
    /* Timer Styles */
    .timer-container {
        text-align: center;
        padding: 40px 0;
    }
    
    .timer-display {
        font-size: 72px;
        font-weight: 700;
        color: #333;
        margin: 30px 0;
        font-family: 'Courier New', monospace;
    }
    
    .timer-motto {
        font-size: 18px;
        color: #6c757d;
        margin-bottom: 30px;
        font-style: italic;
    }
    
    .timer-controls {
        display: flex;
        gap: 15px;
        justify-content: center;
    }
    
    .timer-btn {
        padding: 15px 30px;
        border: none;
        border-radius: 25px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        font-size: 16px;
        min-width: 120px;
    }
    
    .timer-btn.start {
        background: #51cf66;
        color: white;
    }
    
    .timer-btn.pause {
        background: #ffd43b;
        color: white;
    }
    
    .timer-btn.reset {
        background: #ff6b6b;
        color: white;
    }
    
    .timer-btn:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(0,0,0,0.2);
    }
    
    /* Motivation Zone */
    .motivation-content {
        text-align: center;
    }
    
    .daily-quote {
        background: #f8f9fa;
        padding: 30px;
        border-radius: 15px;
        margin-bottom: 30px;
        border-left: 5px solid #667eea;
    }
    
    .quote-text {
        font-size: 20px;
        font-style: italic;
        color: #495057;
        line-height: 1.6;
        margin-bottom: 15px;
    }
    
    .streak-motivation {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 25px;
        border-radius: 15px;
        margin-bottom: 30px;
    }
    
    .streak-motivation-text {
        font-size: 24px;
        font-weight: 700;
        margin-bottom: 10px;
    }
    
    .stats-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 20px;
        margin-top: 20px;
    }
    
    .stat-card {
        background: #f8f9fa;
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .stat-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
    }
    
    .stat-value {
        font-size: 32px;
        font-weight: 700;
        color: #667eea;
        margin-bottom: 10px;
    }
    
    .stat-label {
        font-size: 14px;
        color: #6c757d;
        font-weight: 600;
    }
    
    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_section' not in st.session_state:
    st.session_state.current_section = 'dashboard'

if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False

if 'timer_time' not in st.session_state:
    st.session_state.timer_time = 25 * 60  # 25 minutes in seconds

if 'timer_start_time' not in st.session_state:
    st.session_state.timer_start_time = None

if 'current_month' not in st.session_state:
    st.session_state.current_month = datetime.now().month

if 'current_year' not in st.session_state:
    st.session_state.current_year = datetime.now().year

# Sidebar
with st.sidebar:
    st.markdown("""
    <div class="sidebar-content">
        <div class="logo-section">
            <div class="logo">TT</div>
            <h1 class="app-title">Task Tackler</h1>
        </div>
        
        <div class="streak-card">
            <div class="streak-label">Current Streak</div>
            <div class="streak-count">3 Days</div>
            <div class="streak-fire">🔥</div>
        </div>
        
        <div class="nav-title">Main Menu</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation buttons
    if st.button("📊 Dashboard", key="nav_dashboard", use_container_width=True):
        st.session_state.current_section = 'dashboard'
        st.rerun()
    
    if st.button("📅 AI Smart Calendar", key="nav_calendar", use_container_width=True):
        st.session_state.current_section = 'calendar'
        st.rerun()
    
    if st.button("⏱️ Focus Timer", key="nav_timer", use_container_width=True):
        st.session_state.current_section = 'timer'
        st.rerun()
    
    if st.button("💪 Motivation Zone", key="nav_motivation", use_container_width=True):
        st.session_state.current_section = 'motivation'
        st.rerun()

# Main content area
st.markdown("""
<div class="main-header">
    <h1 class="page-title" id="pageTitle">""" + st.session_state.current_section.title() + """</h1>
    <div class="user-profile">
        <div class="user-avatar">JS</div>
        <span class="user-name">Jastine Mae Siega</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Dashboard Section
if st.session_state.current_section == 'dashboard':
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upcoming Deadlines
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📅 Upcoming Deadlines</h2>
            <div class="deadline-item">
                <div class="deadline-info">
                    <div class="deadline-subject">System Fundamentals</div>
                    <div class="deadline-date">Due: Oct 5, 2025</div>
                </div>
                <span class="deadline-badge">Tomorrow</span>
            </div>
            <div class="deadline-item">
                <div class="deadline-info">
                    <div class="deadline-subject">Application Devt.</div>
                    <div class="deadline-date">Due: Oct 6, 2025</div>
                </div>
                <span class="deadline-badge">2 days</span>
            </div>
            <div class="deadline-item">
                <div class="deadline-info">
                    <div class="deadline-subject">Rizal</div>
                    <div class="deadline-date">Due: Oct 4, 2025</div>
                </div>
                <span class="deadline-badge">Today</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Study History
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📚 Study History</h2>
            <table class="study-table">
                <thead>
                    <tr>
                        <th>Date</th>
                        <th>Subject</th>
                        <th>Hours</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Sept 29</td>
                        <td>System Fundamentals</td>
                        <td><span class="hours-badge">4h</span></td>
                    </tr>
                    <tr>
                        <td>Oct 2</td>
                        <td>Application Devt.</td>
                        <td><span class="hours-badge">7h</span></td>
                    </tr>
                    <tr>
                        <td>Oct 1</td>
                        <td>Rizal</td>
                        <td><span class="hours-badge">2h</span></td>
                    </tr>
                </tbody>
            </table>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Weekly Study Hours
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📊 Weekly Study Hours</h2>
            <div class="week-grid">
                <div class="day-cell">
                    <div class="day-label">Mon</div>
                    <div class="hours">4h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Tue</div>
                    <div class="hours">5h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Wed</div>
                    <div class="hours">6h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Thu</div>
                    <div class="hours">7h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Fri</div>
                    <div class="hours">8h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Sat</div>
                    <div class="hours">9h</div>
                </div>
                <div class="day-cell">
                    <div class="day-label">Sun</div>
                    <div class="hours">10h</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # AI Smart Calendar (Dashboard version)
        def generate_calendar(year, month):
            cal = calendar.monthcalendar(year, month)
            month_name = calendar.month_name[month]
            
            html = f"""
            <div class="card">
                <h2 class="card-title">🤖 AI Smart Calendar</h2>
                <div class="calendar-header">
                    <div class="calendar-month">{month_name} {year}</div>
                    <div class="calendar-nav">
                        <button onclick="changeMonth(-1)">‹</button>
                        <button onclick="changeMonth(1)">›</button>
                    </div>
                </div>
                <div class="calendar-grid">
            """
            
            # Day headers
            days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
            for day in days:
                html += f'<div class="calendar-day header">{day}</div>'
            
            # Calendar days
            today = datetime.now()
            for week in cal:
                for day in week:
                    if day == 0:
                        html += '<div class="calendar-day other-month"></div>'
                    else:
                        is_today = (year == today.year and month == today.month and day == today.day)
                        today_class = "today" if is_today else ""
                        html += f'<div class="calendar-day {today_class}">{day}</div>'
            
            html += """
                </div>
            </div>
            """
            return html
        
        st.markdown(generate_calendar(st.session_state.current_year, st.session_state.current_month), unsafe_allow_html=True)

# Calendar Section
elif st.session_state.current_section == 'calendar':
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # AI Smart Calendar (Main version)
        def generate_main_calendar(year, month):
            cal = calendar.monthcalendar(year, month)
            month_name = calendar.month_name[month]
            
            html = f"""
            <div class="card">
                <h2 class="card-title">📅 AI Smart Calendar</h2>
                <div class="calendar-header">
                    <div class="calendar-month">{month_name} {year}</div>
                    <div class="calendar-nav">
                        <button onclick="changeMonth(-1)">‹</button>
                        <button onclick="changeMonth(1)">›</button>
                    </div>
                </div>
                <div class="calendar-grid">
            """
            
            # Day headers
            days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
            for day in days:
                html += f'<div class="calendar-day header">{day}</div>'
            
            # Calendar days
            today = datetime.now()
            for week in cal:
                for day in week:
                    if day == 0:
                        html += '<div class="calendar-day other-month"></div>'
                    else:
                        is_today = (year == today.year and month == today.month and day == today.day)
                        today_class = "today" if is_today else ""
                        html += f'<div class="calendar-day {today_class}">{day}</div>'
            
            html += """
                </div>
            </div>
            """
            return html
        
        st.markdown(generate_main_calendar(st.session_state.current_year, st.session_state.current_month), unsafe_allow_html=True)
    
    with col2:
        # Today's Schedule
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📋 Today's Schedule</h2>
            <div class="today-schedule">
                <div class="schedule-item">
                    <div class="schedule-time">10:00 AM</div>
                    <div class="schedule-task">System Fundamentals</div>
                </div>
                <div class="schedule-item">
                    <div class="schedule-time">01:00 PM</div>
                    <div class="schedule-task">Application Making</div>
                </div>
                <div class="schedule-item">
                    <div class="schedule-time">07:00 PM</div>
                    <div class="schedule-task">Rizal History</div>
                </div>
                <div class="schedule-item">
                    <div class="schedule-time">09:00 PM</div>
                    <div class="schedule-task">Review & Planning</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# Timer Section
elif st.session_state.current_section == 'timer':
    # Update timer if running
    if st.session_state.timer_running and st.session_state.timer_start_time:
        elapsed = time.time() - st.session_state.timer_start_time
        remaining = max(0, st.session_state.timer_time - elapsed)
        if remaining <= 0:
            st.session_state.timer_running = False
            st.session_state.timer_start_time = None
            st.success("Focus session completed! 🎉")
        else:
            st.session_state.timer_time = remaining
    
    # Display timer
    minutes = int(st.session_state.timer_time // 60)
    seconds = int(st.session_state.timer_time % 60)
    timer_display = f"{minutes:02d}:{seconds:02d}"
    
    st.markdown(f"""
    <div class="card">
        <div class="timer-container">
            <h2 class="card-title">⏱️ Focus Timer</h2>
            <div class="timer-motto">Focus now, succeed later!</div>
            <div class="timer-display">{timer_display}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Timer controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Start", key="timer_start", use_container_width=True):
            if not st.session_state.timer_running:
                st.session_state.timer_running = True
                st.session_state.timer_start_time = time.time()
                st.rerun()
    
    with col2:
        if st.button("Pause", key="timer_pause", use_container_width=True):
            if st.session_state.timer_running:
                st.session_state.timer_running = False
                st.session_state.timer_start_time = None
                st.rerun()
    
    with col3:
        if st.button("Reset", key="timer_reset", use_container_width=True):
            st.session_state.timer_running = False
            st.session_state.timer_start_time = None
            st.session_state.timer_time = 25 * 60
            st.rerun()
    
    # Auto-refresh when timer is running
    if st.session_state.timer_running:
        time.sleep(1)
        st.rerun()

# Motivation Zone Section
elif st.session_state.current_section == 'motivation':
    st.markdown("""
    <div class="card">
        <div class="motivation-content">
            <h2 class="card-title">💪 Motivation Zone</h2>
            
            <div class="daily-quote">
                <div class="quote-text">
                    "Believe in yourself! You are capable of amazing things when you put your mind to it. Every small step forward is progress worth celebrating."
                </div>
                <div style="font-weight: 600; color: #667eea;">Daily Quote of the Day</div>
            </div>

            <div class="streak-motivation">
                <div class="streak-motivation-text">Day 3 Streak - Keep going! 🔥</div>
                <div>You're building amazing habits!</div>
            </div>

            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-value">2</div>
                    <div class="stat-label">Tasks Completed</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">9</div>
                    <div class="stat-label">Total Study Time</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">87%</div>
                    <div class="stat-label">Focus Rate</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">12</div>
                    <div class="stat-label">Goals Achieved</div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Calendar navigation buttons
if st.session_state.current_section in ['dashboard', 'calendar']:
    col1, col2 = st.columns([1, 1])
    
    with col1:
        if st.button("Previous Month", key="prev_month"):
            if st.session_state.current_month == 1:
                st.session_state.current_month = 12
                st.session_state.current_year -= 1
            else:
                st.session_state.current_month -= 1
            st.rerun()
    
    with col2:
        if st.button("Next Month", key="next_month"):
            if st.session_state.current_month == 12:
                st.session_state.current_month = 1
                st.session_state.current_year += 1
            else:
                st.session_state.current_month += 1
            st.rerun()
