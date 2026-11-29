import streamlit as st
import pandas as pd
import plotly.express as px
import random
from datetime import datetime

# ==========================================================
# EXAMORA AI - INTELLIGENT EXAMINATION PLATFORM
# Single-file Python Application
# ==========================================================

st.set_page_config(
    page_title="Examora AI | Examination Platform",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------ THEME ------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f5f7ff, #edf2ff);
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827, #1e1b4b, #312e81);
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.block-container {
    padding-top: 1.8rem;
}
.metric-card {
    background: white;
    border: 1px solid #e5e7eb;
    padding: 22px;
    border-radius: 16px;
    box-shadow: 0 5px 20px rgba(30,41,59,.05);
}
.hero {
    padding: 24px;
    border-radius: 20px;
    background: linear-gradient(120deg, #111827, #3730a3, #6366f1);
    color: white;
    margin-bottom: 22px;
}
.hero h1 {
    color: white !important;
}
div.stButton > button {
    border-radius: 10px;
    font-weight: 600;
}
footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ------------------ SESSION STATE ------------------

def initialize_state():

    defaults = {
        "students": [],
        "results": [],
        "questions": [],
        "exam_active": False,
        "exam_answers": {},
        "exam_submitted": False,
        "current_exam": None,
        "exam_result": None
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

initialize_state()

# ------------------ FUNCTIONS ------------------

def calculate_percentage(obtained, total):

    if total <= 0:
        return 0

    return round((obtained / total) * 100, 2)


def calculate_grade(percent):

    if percent >= 90:
        return "A+"
    elif percent >= 80:
        return "A"
    elif percent >= 70:
        return "B"
    elif percent >= 60:
        return "C"
    elif percent >= 50:
        return "D"
    else:
        return "F"


def get_status(percent):

    return "Pass" if percent >= 50 else "Needs Improvement"


def calculate_exam_result(questions, answers):

    correct = 0
    attempted = 0

    for index, question in enumerate(questions):

        answer = answers.get(index)

        if answer is not None:
            attempted += 1

            if answer == question["answer"]:
                correct += 1

    total = len(questions)

    percentage = calculate_percentage(correct, total)

    return {
        "correct": correct,
        "incorrect": attempted - correct,
        "unattempted": total - attempted,
        "total": total,
        "percentage": percentage,
        "grade": calculate_grade(percentage),
        "status": get_status(percentage)
    }


def add_result(result):

    st.session_state.results.append(result)


def reset_exam():

    st.session_state.exam_active = False
    st.session_state.exam_answers = {}
    st.session_state.exam_submitted = False
    st.session_state.current_exam = None
    st.session_state.exam_result = None


# ------------------ SAMPLE QUESTION BANK ------------------

SAMPLE_QUESTIONS = [
    {
        "subject": "Python",
        "question": "Which data type stores True or False values?",
        "options": ["Integer", "Boolean", "String", "Float"],
        "answer": "Boolean"
    },
    {
        "subject": "Python",
        "question": "Which keyword is used to define a function?",
        "options": ["function", "method", "def", "define"],
        "answer": "def"
    },
    {
        "subject": "Python",
        "question": "Which collection stores key-value pairs?",
        "options": ["List", "Tuple", "Set", "Dictionary"],
        "answer": "Dictionary"
    },
    {
        "subject": "Machine Learning",
        "question": "Which algorithm is commonly used for classification?",
        "options": [
            "Linear Regression",
            "Decision Tree",
            "Pandas",
            "Matplotlib"
        ],
        "answer": "Decision Tree"
    },
    {
        "subject": "Machine Learning",
        "question": "What is supervised learning?",
        "options": [
            "Learning without data",
            "Learning from labeled data",
            "Deleting data",
            "Only visualization"
        ],
        "answer": "Learning from labeled data"
    },
    {
        "subject": "Data Analytics",
        "question": "Which Python library is used for tabular data analysis?",
        "options": ["Pandas", "Turtle", "Flask", "Pygame"],
        "answer": "Pandas"
    },
    {
        "subject": "Data Analytics",
        "question": "Which chart is suitable for comparing categories?",
        "options": ["Bar Chart", "Random Text", "Password", "Code Editor"],
        "answer": "Bar Chart"
    },
    {
        "subject": "Database",
        "question": "What does SQL stand for?",
        "options": [
            "Simple Query Language",
            "Structured Query Language",
            "System Question Logic",
            "Software Quality List"
        ],
        "answer": "Structured Query Language"
    },
    {
        "subject": "Database",
        "question": "Which command retrieves data from a database?",
        "options": ["INSERT", "DELETE", "SELECT", "UPDATE"],
        "answer": "SELECT"
    },
    {
        "subject": "Computer Science",
        "question": "Which data structure follows FIFO?",
        "options": ["Stack", "Queue", "Tree", "Graph"],
        "answer": "Queue"
    }
]

# ------------------ SIDEBAR ------------------

with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:10px;">
        <h1>🎓 EXAMORA</h1>
        <p>AI Examination Platform</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "MAIN MENU",
        [
            "Dashboard",
            "Student Management",
            "Online Examination",
            "Results Center",
            "Analytics",
            "Question Bank",
            "About System"
        ]
    )

    st.divider()

    st.markdown("### System Status")
    st.success("Application Active")
    st.caption("Python Examination Engine")
    st.caption("Version 2.0")

# ------------------ DASHBOARD ------------------

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Examora AI Dashboard</h1>
        <p>Intelligent Examination, Assessment and Academic Analytics</p>
    </div>
    """, unsafe_allow_html=True)

    total_students = len(st.session_state.students)
    total_results = len(st.session_state.results)

    if total_results:

        average = sum(
            r["percentage"]
            for r in st.session_state.results
        ) / total_results

        pass_rate = sum(
            1 for r in st.session_state.results
            if r["percentage"] >= 50
        ) / total_results * 100

    else:
        average = 0
        pass_rate = 0

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Registered Students", total_students)
    c2.metric("Exam Records", total_results)
    c3.metric("Average Performance", f"{average:.1f}%")
    c4.metric("Pass Rate", f"{pass_rate:.1f}%")

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Platform Overview")

        st.info("👥 Student Registration and Management")
        st.info("📝 Online Multiple Choice Examinations")
        st.info("🧮 Automatic Result Calculation")
        st.info("📊 Performance Analytics")
        st.info("📁 CSV Data Export")

    with right:

        st.subheader("Quick Actions")

        if st.button("➕ Register Student", use_container_width=True):
            st.session_state.quick_student = True
            st.info("Open Student Management from the sidebar.")

        if st.button("📝 Start Examination", use_container_width=True):
            st.info("Open Online Examination from the sidebar.")

        if st.button("📊 View Analytics", use_container_width=True):
            st.info("Open Analytics from the sidebar.")

    if st.session_state.results:

        st.subheader("Recent Examination Activity")

        recent = pd.DataFrame(
            st.session_state.results[-10:]
        )

        st.dataframe(
            recent,
            use_container_width=True,
            hide_index=True
        )

    st.markdown("### System Capabilities")

    a, b, c = st.columns(3)

    a.markdown("**Assessment Engine**")
    a.caption("Automated MCQ evaluation and result processing.")

    b.markdown("**Analytics Engine**")
    b.caption("Performance summaries and visual insights.")

    c.markdown("**Data Management**")
    c.caption("Organized student and examination records.")

# ------------------ STUDENT MANAGEMENT ------------------

elif page == "Student Management":

    st.title("👥 Student Management Center")

    tab1, tab2 = st.tabs([
        "Register Student",
        "Student Directory"
    ])

    with tab1:

        with st.form("register_student"):

            sid = st.text_input("Student ID / Roll Number")
            name = st.text_input("Full Name")
            department = st.text_input("Department")
            semester = st.selectbox(
                "Semester",
                [str(i) for i in range(1, 9)]
            )
            email = st.text_input("Email")

            submit = st.form_submit_button(
                "Register Student",
                type="primary"
            )

        if submit:

            if not sid.strip() or not name.strip():
                st.error("Student ID and Name are required.")

            elif any(
                s["student_id"] == sid
                for s in st.session_state.students
            ):
                st.error("Student ID already exists.")

            else:

                st.session_state.students.append({
                    "student_id": sid.strip(),
                    "name": name.strip(),
                    "department": department,
                    "semester": semester,
                    "email": email
                })

                st.success("Student registered successfully!")
                st.rerun()

    with tab2:

        students = st.session_state.students

        search = st.text_input(
            "Search Student",
            placeholder="Name, ID, Department..."
        )

        if search:

            students = [
                s for s in students
                if search.lower() in str(s).lower()
            ]

        if students:

            df = pd.DataFrame(students)

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            selected_id = st.selectbox(
                "Select Student to Remove",
                [s["student_id"] for s in st.session_state.students]
            )

            if st.button("Delete Selected Student"):

                st.session_state.students = [
                    s for s in st.session_state.students
                    if s["student_id"] != selected_id
                ]

                st.session_state.results = [
                    r for r in st.session_state.results
                    if r["student_id"] != selected_id
                ]

                st.success("Student and linked results deleted.")
                st.rerun()

        else:

            st.info("No student records found.")

# ------------------ ONLINE EXAMINATION ------------------

elif page == "Online Examination":

    st.title("📝 Online Examination Center")

    st.caption(
        "Create a practice examination and evaluate answers automatically."
    )

    if not st.session_state.exam_active:

        st.subheader("Examination Setup")

        exam_title = st.text_input(
            "Examination Title",
            value="Python & AI Practice Examination"
        )

        student_choice = None

        if st.session_state.students:

            student_choice = st.selectbox(
                "Select Registered Student",
                st.session_state.students,
                format_func=lambda s:
                f"{s['student_id']} — {s['name']}"
            )

        else:

            student_name = st.text_input(
                "Candidate Name"
            )

            student_id = st.text_input(
                "Candidate ID"
            )

            student_choice = {
                "name": student_name,
                "student_id": student_id,
                "department": "Independent Candidate",
                "semester": ""
            }

        subject_filter = st.multiselect(
            "Select Subjects",
            ["Python", "Machine Learning", "Data Analytics",
             "Database", "Computer Science"],
            default=[
                "Python",
                "Machine Learning",
                "Data Analytics",
                "Database",
                "Computer Science"
            ]
        )

        question_count = st.slider(
            "Number of Questions",
            min_value=3,
            max_value=10,
            value=5
        )

        if st.button("🚀 Start Examination", type="primary"):

            if not exam_title.strip():
                st.error("Enter an examination title.")

            elif not student_choice["name"].strip():
                st.error("Enter or select a candidate.")

            elif not student_choice["student_id"].strip():
                st.error("Candidate ID is required.")

            else:

                pool = [
                    q for q in SAMPLE_QUESTIONS
                    if q["subject"] in subject_filter
                ]

                if len(pool) < 1:
                    st.error("Select at least one available subject.")

                else:

                    selected_questions = random.sample(
                        pool,
                        min(question_count, len(pool))
                    )

                    st.session_state.current_exam = {
                        "title": exam_title,
                        "student": student_choice,
                        "questions": selected_questions,
                        "started_at": datetime.now().isoformat()
                    }

                    st.session_state.exam_answers = {}
                    st.session_state.exam_active = True
                    st.session_state.exam_submitted = False
                    st.session_state.exam_result = None

                    st.rerun()

    else:

        exam = st.session_state.current_exam

        st.warning(
            "Examination in progress. Review your answers before submission."
        )

        st.subheader(exam["title"])

        st.write(
            f"Candidate: **{exam['student']['name']}**"
        )

        questions = exam["questions"]

        st.progress(
            len(st.session_state.exam_answers) / len(questions)
        )

        for i, question in enumerate(questions):

            st.markdown(
                f"### Question {i + 1}"
            )

            st.write(question["question"])

            answer = st.radio(
                "Select your answer",
                question["options"],
                index=None,
                key=f"question_{i}",
                label_visibility="collapsed"
            )

            if answer is not None:
                st.session_state.exam_answers[i] = answer
            else:
                st.session_state.exam_answers.pop(i, None)

            st.caption(
                f"Subject: {question['subject']}"
            )

            st.divider()

        if st.button(
            "Submit Examination",
            type="primary",
            use_container_width=True
        ):

            evaluation = calculate_exam_result(
                questions,
                st.session_state.exam_answers
            )

            result = {
                "student_id": exam["student"]["student_id"],
                "student_name": exam["student"]["name"],
                "exam_name": exam["title"],
                "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "correct": evaluation["correct"],
                "incorrect": evaluation["incorrect"],
                "unattempted": evaluation["unattempted"],
                "total": evaluation["total"],
                "percentage": evaluation["percentage"],
                "grade": evaluation["grade"],
                "status": evaluation["status"]
            }

            add_result(result)

            st.session_state.exam_result = result
            st.session_state.exam_submitted = True
            st.session_state.exam_active = False

            st.rerun()

    # Submitted result

    if st.session_state.exam_submitted:

        result = st.session_state.exam_result

        if result:

            st.success("Examination submitted successfully!")

            st.subheader("Your Result")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Correct Answers",
                f"{result['correct']}/{result['total']}"
            )

            c2.metric(
                "Percentage",
                f"{result['percentage']}%"
            )

            c3.metric(
                "Grade",
                result["grade"]
            )

            st.write(
                f"**Status:** {result['status']}"
            )

            st.write(
                f"Incorrect: {result['incorrect']} | "
                f"Unattempted: {result['unattempted']}"
            )

        if st.button("Start New Examination"):

            reset_exam()
            st.rerun()

# ------------------ RESULTS CENTER ------------------

elif page == "Results Center":

    st.title("📋 Examination Results Center")

    results = st.session_state.results

    if not results:

        st.info("No results have been generated yet.")

    else:

        df = pd.DataFrame(results)

        st.metric(
            "Total Results",
            len(df)
        )

        search = st.text_input(
            "Search results by student or examination"
        )

        if search:

            df = df[
                df.astype(str).apply(
                    lambda row: row.str.contains(
                        search,
                        case=False,
                        na=False
                    ).any(),
                    axis=1
                )
            ]

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "⬇ Download Results CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="examora_results.csv",
            mime="text/csv"
        )

        st.divider()

        st.subheader("Result Details")

        if not df.empty:

            selected = st.selectbox(
                "Select Candidate",
                df["student_name"].tolist()
            )

            student_results = df[
                df["student_name"] == selected
            ]

            st.dataframe(
                student_results,
                use_container_width=True,
                hide_index=True
            )

# ------------------ ANALYTICS ------------------

elif page == "Analytics":

    st.title("📈 Academic Analytics Studio")

    results = st.session_state.results

    if not results:

        st.info(
            "Complete an examination to generate analytics."
        )

    else:

        df = pd.DataFrame(results)

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Average Score",
            f"{df['percentage'].mean():.2f}%"
        )
