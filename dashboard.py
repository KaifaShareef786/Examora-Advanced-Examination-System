import streamlit as st
import plotly.express as px

from database import students_df, results_df
from utils.calculations import percentage


def render():

    st.title("🎓 Examora AI Dashboard")

    st.markdown(
        "### Examination Performance & Academic Overview"
    )

    students = students_df()
    results = results_df()

    total_students = len(students)
    total_results = len(results)

    if total_results > 0:

        results = results.copy()

        results["percentage"] = results.apply(
            lambda row: percentage(
                row["obtained"],
                row["total"]
            ),
            axis=1
        )

        average = results["percentage"].mean()

        pass_rate = (
            results["percentage"] >= 50
        ).mean() * 100

        highest = results["percentage"].max()

    else:

        average = 0
        pass_rate = 0
        highest = 0

    # KPI cards

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Registered Students",
        total_students
    )

    col2.metric(
        "Examination Records",
        total_results
    )

    col3.metric(
        "Average Performance",
        f"{average:.2f}%"
    )

    col4.metric(
        "Pass Rate",
        f"{pass_rate:.1f}%"
    )

    st.divider()

    # Charts

    if results.empty:

        st.info(
            "Add students and examination results "
            "to activate the dashboard analytics."
        )

        st.markdown("### Platform Modules")

        a, b, c = st.columns(3)

        a.info("Student Management")
        b.info("Examination Management")
        c.info("Performance Analytics")

        return

    st.subheader("Academic Performance Analytics")

    left, right = st.columns(2)

    with left:

        subject_avg = (
            results.groupby("subject")["percentage"]
            .mean()
            .reset_index()
        )

        fig = px.bar(
            subject_avg,
            x="subject",
            y="percentage",
            title="Average Performance by Subject",
            text_auto=".1f"
        )

        fig.update_layout(
            yaxis_title="Average Percentage",
            xaxis_title="Subject",
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        fig = px.histogram(
            results,
            x="percentage",
            nbins=10,
            title="Marks Distribution",
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Top performance

    st.subheader("Highest Recorded Performance")

    st.metric(
        "Highest Percentage",
        f"{highest:.2f}%"
    )

    # Recent results

    st.subheader("Recent Examination Records")

    st.dataframe(
        results[
            [
                "name",
                "student_id",
                "exam_name",
                "subject",
                "obtained",
                "total",
                "percentage"
            ]
        ].head(20),
        use_container_width=True,
        hide_index=True
    )
