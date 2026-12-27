import plotly.express as px
import streamlit as st

from components.charts import style_chart
from services.state import get_current_incidents


def render():
    st.header("Management Command Dashboard")
    st.caption("Operational ownership, team workload and SLA governance")

    current = get_current_incidents()
    active = current[current["Status"] != "Resolved"]

    open_count = len(active)
    resolved_count = len(
        current[current["Status"] == "Resolved"]
    )
    breached_count = len(
        active[active["SLA Status"] == "Breached"]
    )
    at_risk_count = len(
        active[active["SLA Status"] == "At Risk"]
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Open Incidents", open_count)
    c2.metric("Resolved Incidents", resolved_count)
    c3.metric("SLA Breaches", breached_count)
    c4.metric("SLA At Risk", at_risk_count)

    st.subheader("Incident Status Distribution")

    status_data = (
        current["Status"].value_counts().reset_index()
    )
    status_data.columns = ["Status", "Count"]

    fig = px.pie(
        status_data,
        names="Status",
        values="Count",
        hole=0.55,
        color_discrete_sequence=[
            "#38bdf8", "#f59e0b", "#ef4444", "#22c55e"
        ]
    )

    fig = style_chart(fig)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Team-wise Workload")

    workload = (
        active.groupby("Assigned Team")
        .size()
        .reset_index(name="Open Incidents")
    )

    if not workload.empty:

        fig = px.bar(
            workload,
            x="Assigned Team",
            y="Open Incidents",
            color="Open Incidents",
            color_continuous_scale="Blues"
        )

        fig = style_chart(fig)
        st.plotly_chart(fig, use_container_width=True)

    else:
        st.success("No active incidents.")

    st.subheader("Management Attention Required")

    attention = active[
        (active["SLA Status"] == "Breached") |
        (active["Severity"] == "P1")
    ]

    if not attention.empty:

        st.error(
            f"{len(attention)} incident(s) require management attention."
        )

        st.dataframe(
            attention[
                [
                    "Incident ID", "Application", "Severity",
                    "Assigned Team", "Owner", "Status", "SLA Status"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.success("No critical incidents requiring escalation.")

    st.subheader("Complete Operational Register")

    st.dataframe(
        current,
        use_container_width=True,
        hide_index=True
    )
