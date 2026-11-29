import streamlit as st
from database import init_db
from pages import dashboard, students, examinations, analytics, reports

st.set_page_config(
    page_title="Examora AI | Intelligent Examination Platform",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()

# Load custom styling
with open("assets/style.css", "r", encoding="utf-8") as file:
    css = file.read()

st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown("""
<div class="brand">
    <h1>🎓 EXAMORA AI</h1>
    <p>Intelligent Examination Platform</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview Dashboard",
        "Student Management",
        "Examinations & Results",
        "Analytics Studio",
        "Reports & Exports"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### System Information")
st.sidebar.success("Database Connected")
st.sidebar.caption("Python Analytics Engine")
st.sidebar.caption("Version 1.0.0")

# Page routing
if page == "Overview Dashboard":
    dashboard.render()

elif page == "Student Management":
    students.render()

elif page == "Examinations & Results":
    examinations.render()

elif page == "Analytics Studio":
    analytics.render()

elif page == "Reports & Exports":
    reports.render()

st.markdown("""
<div class="footer">
EXAMORA AI • Intelligent Examination & Academic Analytics Platform
<br>
Developed using Python, Streamlit, SQLite and Data Analytics
</div>
""", unsafe_allow_html=True)
