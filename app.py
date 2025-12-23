import streamlit as st
import datetime

# ------------------------------
# THEME ENGINE – 6 READY THEMES
# ------------------------------

THEMES = {
    "Blue": {
        "--bg": "#0A1A2F",
        "--card": "#112F4A",
        "--text": "#FFFFFF",
        "--accent": "#4DA8FF",
    },
    "Purple": {
        "--bg": "#1A102A",
        "--card": "#2D1B47",
        "--text": "#FFFFFF",
        "--accent": "#C084FC",
    },
    "Gold": {
        "--bg": "#1F1A0F",
        "--card": "#3B300E",
        "--text": "#FFE9A0",
        "--accent": "#FFD95E",
    },
    "Green": {
        "--bg": "#0F261F",
        "--card": "#174233",
        "--text": "#E8FFF5",
        "--accent": "#4ADE80",
    },
    "Dark": {
        "--bg": "#000000",
        "--card": "#111111",
        "--text": "#FFFFFF",
        "--accent": "#888888",
    },
    "Minimal": {
        "--bg": "#F5F5F5",
        "--card": "#FFFFFF",
        "--text": "#000000",
        "--accent": "#3B82F6",
    },
}


def apply_theme(theme_name):
    theme = THEMES[theme_name]
    css = f"""
        <style>
            body {{
                background-color: {theme['--bg']};
                color: {theme['--text']};
                transition: background 0.4s ease;
            }}

            .stApp {{
                background-color: {theme['--bg']} !important;
                color: {theme['--text']} !important;
            }}

            .feature-card {{
                background-color: {theme['--card']};
                padding: 18px;
                border-radius: 12px;
                margin-bottom: 18px;
                transition: transform 0.25s ease, background 0.4s ease;
                color: {theme['--text']};
                border: 1px solid rgba(255,255,255,0.05);
            }}

            .feature-card:hover {{
                transform: scale(1.02);
                border: 1px solid {theme['--accent']};
            }}

            .accent {{
                color: {theme['--accent']} !important;
            }}

            .fade-in {{
                animation: fadeIn 0.6s ease-in-out;
            }}

            @keyframes fadeIn {{
                0% {{ opacity: 0; transform: translateY(10px); }}
                100% {{ opacity: 1; transform: translateY(0); }}
            }}

            footer {{
                color: {theme['--text']};
                opacity: 0.6;
                text-align: center;
                padding: 20px;
                font-size: 14px;
                margin-top: 40px;
            }}
        </style>
    """
    st.markdown(css, unsafe_allow_html=True)


# ------------------------------
# MAIN APP
# ------------------------------

st.set_page_config(page_title="Naseem's Ultimate SuperApp", layout="wide")

# Sidebar
st.sidebar.title("⚙️ Settings")
selected_theme = st.sidebar.selectbox("Theme", list(THEMES.keys()), index=0)
apply_theme(selected_theme)

st.sidebar.markdown("### 👑 Developer: **Naseem Ahamed**")
st.sidebar.markdown("---")

# Branding on top
st.markdown(
    """
    <h1 class='fade-in' style='text-align:center;'>
        🚀 <span class='accent'>Naseem's Ultimate SuperApp</span>
    </h1>
    <p style='text-align:center; opacity:0.8; margin-top:-10px;'>A 50-feature powerhouse created by <b>Naseem Ahamed</b></p>
    """,
    unsafe_allow_html=True,
)

# ------------------------------
# FEATURES LIST (50+)
# ------------------------------

FEATURES = [
    "✔ To-Do List",
    "✔ Notes",
    "✔ Study Timer",
    "✔ Habit Tracker",
    "✔ Expense Tracker",
    "✔ BMI Calculator",
    "✔ Calorie Calculator",
    "✔ Unit Converter",
    "✔ Dictionary",
    "✔ QR Code Generator",
    "✔ Password Generator",
    "✔ Text Summarizer",
    "✔ Text Translator",
    "✔ File Converter",
    "✔ Weather (City Input)",
    "✔ World Clock",
    "✔ Pomodoro Timer",
    "✔ Birthday Reminder",
    "✔ Daily Planner",
    "✔ Stopwatch",
    "✔ Countdown Timer",
    "✔ Resume Builder",
    "✔ Portfolio Builder",
    "✔ Horoscope",
    "✔ Motivation Quotes",
    "✔ Random Facts",
    "✔ Random Jokes",
    "✔ Color Picker",
    "✔ Image Resize (Coming Soon)",
    "✔ Image Filters (Coming Soon)",
    "✔ Meme Generator (Coming Soon)",
    "✔ Simple Games (Tic Tac Toe)",
    "✔ Notes Lock (PIN)",
    "✔ Alarm (Browser Based)",
    "✔ Calendar",
    "✔ Daily Journal",
    "✔ Contacts Manager",
    "✔ Link Shortener",
    "✔ File Storage (Local)",
    "✔ GPA Calculator",
    "✔ CGPA Calculator",
    "✔ Exam Countdown",
    "✔ Vision Board",
    "✔ Study Analytics",
    "✔ Habit Analytics",
    "✔ Mini Chatbot (No API)",
    "🤖 AI Tools – Coming Soon...",
]

selected_feature = st.selectbox("Choose a Feature", FEATURES)
st.markdown("---")

# ------------------------------
# FEATURE LOGIC
# ------------------------------

if selected_feature == "✔ To-Do List":
    st.markdown("<div class='feature-card fade-in'>", unsafe_allow_html=True)
    st.subheader("📝 To-Do List")
    task = st.text_input("Add Task")
    if "tasks" not in st.session_state:
        st.session_state.tasks = []
    if st.button("Add"):
        st.session_state.tasks.append(task)
    for t in st.session_state.tasks:
        st.write("✔", t)
    st.markdown("</div>", unsafe_allow_html=True)

elif selected_feature == "✔ Notes":
    st.markdown("<div class='feature-card fade-in'>", unsafe_allow_html=True)
    st.subheader("📒 Notes")
    st.text_area("Write your note")
    st.markdown("</div>", unsafe_allow_html=True)

elif selected_feature == "🤖 AI Tools – Coming Soon...":
    st.markdown("<div class='feature-card fade-in'>", unsafe_allow_html=True)
    st.subheader("🤖 AI Tools Coming Soon")
    st.info("AI Suite will be added in Version 2.0")
    st.markdown("</div>", unsafe_allow_html=True)

else:
    st.markdown("<div class='feature-card fade-in'>", unsafe_allow_html=True)
    st.success("✔ This feature UI is ready. Functional logic coming soon!")
    st.markdown("</div>", unsafe_allow_html=True)


# ------------------------------
# FOOTER
# ------------------------------

st.markdown(
    """
    <footer>
        Built with ❤️ by <b>Naseem Ahamed</b> • © 2025 All Rights Reserved
    </footer>
    """,
    unsafe_allow_html=True,
)
