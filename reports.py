import streamlit as st

from database import students_df, results_df
from utils.pdf_generator import student_pdf


def render():

    st.title("📄 Reports & Export Center")

    students = students_df()
    results = results_df()

    st.caption(
        "Generate academic reports and export examination data."

    )

    # CSV Export

    st.subheader("Data Export")

    col1, col2 = st.columns(2)

    with col1:

        if not results.empty:

            st.download_button(
                label="⬇ Download Results CSV",
                data=results.to_csv(
                    index=False
                ).encode("utf-8"),
                file_name="examora_results.csv",
                mime="text/csv"
            )

    with col2:

        if not students.empty:

            st.download_button(
                label="⬇ Download Students CSV",
                data=students.to_csv(
                    index=False
                ).encode("utf-8"),
                file_name="examora_students.csv",
                mime="text/csv"
            )

    st.divider()

    # Individual report

    st.subheader("Individual Student Report")

    if students.empty:

        st.info(
            "Register students first to generate reports."
        )

        return

    student_id = st.selectbox(
        "Select Student",
        students["student_id"].tolist(),
        format_func=lambda sid:
            f"{sid} — "
            f"{students[students.student_id == sid].iloc[0]['name']}"
    )

    student = students[
        students["student_id"] == student_id
    ].iloc[0].to_dict()

    if not results.empty:

        records = results[
            results["student_id"] == student_id
        ].to_dict("records")

    else:

        records = []

    st.write(
        f"**Student:** {student['name']}"
    )

    st.write(
        f"**Student ID:** {student['student_id']}"
    )

    st.write(
        f"**Result Entries:** {len(records)}"
    )

    if records:

        pdf_data = student_pdf(
            student,
            records
        )

        st.download_button(
            label="⬇ Generate Student PDF Report",
            data=pdf_data,
            file_name=f"Examora_Report_{student_id}.pdf",
            mime="application/pdf"
        )

    else:

        st.info(
            "No examination results found for this student."
        )

    st.divider()

    st.subheader("System Data")

    st.metric(
        "Registered Students",
        len(students)
    )

    st.metric(
        "Stored Examination Results",
        len(results)
    )
