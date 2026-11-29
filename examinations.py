import streamlit as st
from datetime import date
import pandas as pd

from database import (
    students_df,
    results_df,
    add_result,
    delete_result
)

from utils.validators import validate_marks
from utils.calculations import (
    percentage,
    grade,
    result_status
)


def render():

    st.title("📝 Examinations & Results")

    students = students_df()

    if students.empty:

        st.warning(
            "Please register students first "
            "in Student Management."
        )

        return

    # Add result

    st.subheader("Add Examination Result")

    with st.form("result_entry_form"):

        student_id = st.selectbox(
            "Select Student",
            students["student_id"].tolist(),
            format_func=lambda sid:
                f"{sid} — "
                f"{students[students.student_id == sid].iloc[0]['name']}"
        )

        exam_name = st.text_input(
            "Examination Name",
            placeholder="Midterm Examination"
        )

        subject = st.text_input(
            "Subject",
            placeholder="Machine Learning"
        )

        obtained = st.number_input(
            "Obtained Marks",
            min_value=0.0,
            value=0.0,
            step=1.0
        )

        total = st.number_input(
            "Maximum Marks",
            min_value=1.0,
            value=100.0,
            step=1.0
        )

        exam_date = st.date_input(
            "Examination Date",
            value=date.today()
        )

        notes = st.text_area(
            "Notes / Remarks"
        )

        save = st.form_submit_button(
            "Save Examination Result",
            type="primary"
        )

    if save:

        error = validate_marks(
            obtained,
            total
        )

        if not exam_name.strip():

            st.error(
                "Examination name is required."
            )

        elif not subject.strip():

            st.error(
                "Subject is required."
            )

        elif error:

            st.error(error)

        else:

            try:

                add_result(
                    student_id,
                    exam_name,
                    subject,
                    obtained,
                    total,
                    str(exam_date),
                    notes
                )

                st.success(
                    "Result saved successfully."
                )

                st.rerun()

            except Exception as e:

                st.error(
                    f"Could not save result: {e}"
                )

    st.divider()

    # Results table

    st.subheader("Saved Examination Results")

    results = results_df()

    if results.empty:

        st.info(
            "No examination results available."
        )

        return

    results = results.copy()

    results["Percentage"] = results.apply(
        lambda row: percentage(
            row["obtained"],
            row["total"]
        ),
        axis=1
    )

    results["Grade"] = results["Percentage"].apply(
        grade
    )

    results["Status"] = results["Percentage"].apply(
        result_status
    )

    display_columns = [
        "name",
        "student_id",
        "exam_name",
        "subject",
        "obtained",
        "total",
        "Percentage",
        "Grade",
        "Status",
        "exam_date"
    ]

    st.dataframe(
        results[display_columns],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Delete result

    st.subheader("Delete Result Entry")

    result_id = st.selectbox(
        "Select Result ID",
        results["id"].tolist()
    )

    if st.button(
        "Delete Selected Result"
    ):

        delete_result(
            int(result_id)
        )

        st.success(
            "Result deleted successfully."
        )

        st.rerun()
