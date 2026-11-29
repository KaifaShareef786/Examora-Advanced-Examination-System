import streamlit as st
import plotly.express as px

from database import results_df
from utils.calculations import percentage, grade


def render():

    st.title("📊 Analytics Studio")

    data = results_df()

    if data.empty:

        st.info(
            "Add examination results to activate "
            "the analytics system."
        )

        return

    data = data.copy()

    # Calculate percentages and grades

    data["percentage"] = data.apply(
        lambda row: percentage(
            row["obtained"],
            row["total"]
        ),
        axis=1
    )

    data["grade"] = data["percentage"].apply(
        grade
    )

    # Examination filter

    exams = sorted(
        data["exam_name"].dropna().unique().tolist()
    )

    selected_exams = st.multiselect(
        "Select Examinations",
        exams,
        default=exams
    )

    filtered = data[
        data["exam_name"].isin(selected_exams)
    ]

    if filtered.empty:

        st.warning(
            "No data available for this selection."
        )

        return

    # KPIs

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Average Percentage",
        f"{filtered['percentage'].mean():.2f}%"
    )

    c2.metric(
        "Highest Score",
        f"{filtered['percentage'].max():.2f}%"
    )

    c3.metric(
        "Lowest Score",
        f"{filtered['percentage'].min():.2f}%"
    )

    st.divider()

    # Subject comparison

    st.subheader("Subject Performance Comparison")

    subject_stats = (
        filtered.groupby("subject")["percentage"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        subject_stats,
        x="subject",
        y="percentage",
        color="percentage",
        title="Average Subject Performance",
        text_auto=".2f"
    )

    fig.update_layout(
        template="plotly_white",
        yaxis_title="Percentage",
        xaxis_title="Subject"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Grade distribution

    st.subheader("Grade Distribution")

    grade_counts = (
        filtered["grade"]
        .value_counts()
        .reset_index()
    )

    grade_counts.columns = [
        "Grade",
        "Students"
    ]

    fig = px.pie(
        grade_counts,
        names="Grade",
        values="Students",
        hole=0.45,
        title="Grade Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Performance distribution

    st.subheader("Performance Distribution")

    fig = px.box(
        filtered,
        x="subject",
        y="percentage",
        color="exam_name",
        title="Subject-wise Score Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Marks relationship

    st.subheader("Obtained Marks vs Maximum Marks")

    fig = px.scatter(
        filtered,
        x="total",
        y="obtained",
        color="subject",
        hover_name="name",
        title="Marks Relationship"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Summary

    st.subheader("Statistical Summary")

    summary = (
        filtered.groupby("subject")["percentage"]
        .agg([
            "count",
            "mean",
            "min",
            "max",
            "std"
        ])
        .round(2)
        .reset_index()
    )

    summary.columns = [
        "Subject",
        "Records",
        "Average %",
        "Minimum %",
        "Maximum %",
        "Standard Deviation"
    ]

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Analytics are descriptive summaries of recorded examination data. "
        "They should be used as decision-support information, not as "
        "automatic judgments about individual students."
    )
