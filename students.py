import streamlit as st

from database import (
    students_df,
    add_student,
    update_student,
    delete_student
)

from utils.validators import (
    validate_student,
    validate_email
)


def render():

    st.title("👥 Student Management")

    st.caption(
        "Register, search, update and manage academic student records."
    )

    # Add student

    with st.expander("➕ Register New Student"):

        with st.form("student_registration"):

            student_id = st.text_input(
                "Student ID / Roll Number"
            )

            name = st.text_input(
                "Full Name"
            )

            department = st.text_input(
                "Department"
            )

            semester = st.selectbox(
                "Semester",
                [
                    "1", "2", "3", "4",
                    "5", "6", "7", "8"
                ]
            )

            email = st.text_input(
                "Email Address"
            )

            submit = st.form_submit_button(
                "Register Student",
                type="primary"
            )

        if submit:

            error = validate_student(
                student_id,
                name
            )

            email_error = validate_email(email)

            if error:

                st.error(error)

            elif email_error:

                st.error(email_error)

            else:

                try:

                    add_student(
                        student_id,
                        name,
                        department,
                        semester,
                        email
                    )

                    st.success(
                        "Student registered successfully!"
                    )

                    st.rerun()

                except Exception as e:

                    st.error(
                        f"Registration failed: {e}"
                    )

    st.divider()

    # Load students

    df = students_df()

    st.subheader("Student Directory")

    st.metric(
        "Total Registered Students",
        len(df)
    )

    if df.empty:

        st.info(
            "No student records found. "
            "Register a student to begin."
        )

        return

    # Search

    search = st.text_input(
        "🔍 Search Student",
        placeholder="Search by ID, name or department..."
    )

    if search:

        filtered = df[
            df.astype(str).apply(
                lambda row: row.str.contains(
                    search,
                    case=False,
                    na=False
                ).any(),
                axis=1
            )
        ]

    else:

        filtered = df

    st.dataframe(
        filtered[
            [
                "student_id",
                "name",
                "department",
                "semester",
                "email"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Update records

    st.subheader("✏️ Update Student Information")

    selected_id = st.selectbox(
        "Select Student",
        df["student_id"].tolist()
    )

    row = df[
        df["student_id"] == selected_id
    ].iloc[0]

    with st.form("update_student_form"):

        new_name = st.text_input(
            "Name",
            value=row["name"]
        )

        new_department = st.text_input(
            "Department",
            value=row["department"] or ""
        )

        new_semester = st.text_input(
            "Semester",
            value=row["semester"] or ""
        )

        new_email = st.text_input(
            "Email",
            value=row["email"] or ""
        )

        update = st.form_submit_button(
            "Update Student Record"
        )

    if update:

        error = validate_student(
            selected_id,
            new_name
        )

        email_error = validate_email(
            new_email
        )

        if error:

            st.error(error)

        elif email_error:

            st.error(email_error)

        else:

            update_student(
                selected_id,
                new_name,
                new_department,
                new_semester,
                new_email
            )

            st.success(
                "Student record updated."
            )

            st.rerun()

    # Delete records

    st.subheader("🗑️ Remove Student")

    st.warning(
        "Deleting a student will also delete "
        "their linked result records."
    )

    if st.button(
        "Delete Selected Student",
        type="secondary"
    ):

        delete_student(selected_id)

        st.success(
            "Student record deleted."
        )

        st.rerun()
