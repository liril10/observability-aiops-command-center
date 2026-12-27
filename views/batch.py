import plotly.express as px
import streamlit as st

from components.charts import style_chart
from services.metrics import job_compliance
from services.state import get_jobs


def render():
    jobs = get_jobs()

    st.header("Batch Operations & SLA Governance")
    st.caption("Illustrative enterprise workload monitoring")

    total = len(jobs)
    breaches = len(jobs[jobs["SLA Result"] == "Breach"])

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Jobs", total)
    c2.metric("SLA Breaches", breaches)
    c3.metric(
        "SLA Compliance",
        f"{job_compliance(jobs):.1f}%"
    )

    st.subheader("Job Execution Monitor")

    status_filter = st.multiselect(
        "Filter by job status",
        jobs["Status"].unique(),
        default=list(jobs["Status"].unique())
    )

    filtered = jobs[jobs["Status"].isin(status_filter)]

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        jobs,
        x="Job",
        y=["Duration (min)", "SLA (min)"],
        barmode="group",
        color_discrete_sequence=["#38bdf8", "#f59e0b"]
    )

    fig = style_chart(fig)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Rule-Based Job Recommendations")

    recommendations = {
        "RISK_CALC": (
            "High",
            "Check predecessor dependencies and upstream data."
        ),
        "PAYMENT_BATCH": (
            "Critical",
            "Investigate job logs, validate input data and assess rerun safety."
        ),
        "DATA_ARCHIVE": (
            "Medium",
            "Monitor execution and verify completion within SLA."
        )
    }

    advice = jobs.copy()

    advice["Risk Level"] = advice["Job"].map(
        lambda job: recommendations.get(
            job, ("Normal", "No immediate action required.")
        )[0]
    )

    advice["Recommended Action"] = advice["Job"].map(
        lambda job: recommendations.get(
            job, ("Normal", "No immediate action required.")
        )[1]
    )

    st.dataframe(
        advice,
        use_container_width=True,
        hide_index=True
    )
