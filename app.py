# lifeos_app.py
import streamlit as st
import pandas as pd
from datetime import datetime
import plotly.express as px
from fpdf import FPDF

# ================== PAGE CONFIG ==================
st.set_page_config(page_title="LifeOS", page_icon="🌟", layout="wide")

# ================== THEME ==================
if "theme" not in st.session_state:
    st.session_state.theme = "light"

def toggle_theme():
    st.session_state.theme = "dark" if st.session_state.theme=="light" else "light"

LIGHT = """
<style>
body {background: #f5f7fa !important;}
header {visibility: hidden;}
section.main > div {padding-top:1rem;}
.block {background: rgba(255,255,255,0.65);backdrop-filter: blur(20px);
border-radius:20px;padding:20px; margin-bottom:20px; box-shadow:0 8px 30px rgba(0,0,0,0.05);}
.bigtitle {font-size:36px; font-weight:700; color:#000;}
.subtitle {font-size:16px; color:#333;}
</style>
"""

DARK = """
<style>
body {background: #121212 !important; color:#fff;}
header {visibility:hidden;}
section.main > div {padding-top:1rem;}
.block {background: rgba(20,20,20,0.6);backdrop-filter: blur(20px);
border-radius:20px;padding:20px;margin-bottom:20px; box-shadow:0 8px 30px rgba(0,0,0,0.4);}
.bigtitle {font-size:36px;font-weight:700;color:#fff;}
.subtitle {font-size:16px;color:#ccc;}
</style>
"""

st.markdown(LIGHT if st.session_state.theme=="light" else DARK, unsafe_allow_html=True)

# ================== SIDEBAR ==================
with st.sidebar:
    st.title("🌟 LifeOS")
    menu = st.radio("Navigate", [
        "🏠 Dashboard",
        "🗓️ Habits Tracker",
        "🎓 Skills & Portfolio",
        "🩺 Health Metrics",
        "📝 Mood Tracker",
        "⚙️ Settings"
    ])

# ================== DASHBOARD ==================
if menu=="🏠 Dashboard":
    st.markdown("<div class='bigtitle'>Welcome to LifeOS</div>", unsafe_allow_html=True)
    st.markdown("<div class='subtitle'>Track habits, skills, health, and mood in one app.</div><br>", unsafe_allow_html=True)
    
    st.markdown("<div class='block'><h3>Quick Stats</h3></div>", unsafe_allow_html=True)

# ================== HABITS TRACKER ==================
elif menu=="🗓️ Habits Tracker":
    st.markdown("<div class='bigtitle'>Habits Tracker</div>", unsafe_allow_html=True)
    habits = st.text_area("Enter your habits (comma-separated)", "Exercise,Read,Learn Python")
    habits_list = [h.strip() for h in habits.split(",")]

    st.markdown("<div class='block'>", unsafe_allow_html=True)
    for habit in habits_list:
        st.checkbox(habit)
    st.markdown("</div>", unsafe_allow_html=True)

# ================== SKILLS & PORTFOLIO ==================
elif menu=="🎓 Skills & Portfolio":
    st.markdown("<div class='bigtitle'>Skills & Portfolio</div>", unsafe_allow_html=True)
    skill = st.text_input("Add a Skill")
    if st.button("Add Skill"):
        if "skills" not in st.session_state:
            st.session_state.skills = []
        st.session_state.skills.append(skill)
    st.markdown("<ul>")
    if "skills" in st.session_state:
        for s in st.session_state.skills:
            st.markdown(f"<li>{s}</li>", unsafe_allow_html=True)
    st.markdown("</ul>")

    if st.button("Export Skills as PDF"):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", "B", 16)
        pdf.cell(0, 10, "My Skills Portfolio", ln=True, align="C")
        pdf.ln(10)
        if "skills" in st.session_state:
            for s in st.session_state.skills:
                pdf.cell(0, 10, f"- {s}", ln=True)
        pdf.output("Skills_Portfolio.pdf")
        st.success("PDF saved as Skills_Portfolio.pdf")

# ================== HEALTH METRICS ==================
elif menu=="🩺 Health Metrics":
    st.markdown("<div class='bigtitle'>Health Metrics</div>", unsafe_allow_html=True)
    h = st.number_input("Height (cm)", 100, 250)
    w = st.number_input("Weight (kg)", 30, 200)
    sys = st.number_input("Systolic BP", 80, 250)
    dia = st.number_input("Diastolic BP", 40, 150)
    if st.button("Analyze"):
        bmi = round(w/((h/100)**2),2)
        st.success(f"Your BMI: {bmi}")
        st.progress(min(int(bmi*4),100))

# ================== MOOD TRACKER ==================
elif menu=="📝 Mood Tracker":
    st.markdown("<div class='bigtitle'>Mood Tracker</div>", unsafe_allow_html=True)
    mood = st.selectbox("How are you feeling today?", ["Happy","Sad","Neutral","Stressed","Excited"])
    journal = st.text_area("Write your thoughts / notes")
    if st.button("Save Mood"):
        if "mood_data" not in st.session_state:
            st.session_state.mood_data = []
        st.session_state.mood_data.append({"date": str(datetime.today().date()), "mood": mood, "note": journal})
        st.success("Mood saved!")

# ================== SETTINGS ==================
elif menu=="⚙️ Settings":
    st.markdown("<div class='bigtitle'>Settings</div>", unsafe_allow_html=True)
    st.button("Toggle Light/Dark", on_click=toggle_theme)
    st.write("Version: LifeOS 1.0.0")
