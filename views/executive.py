import plotly.express as px
import streamlit as st

from components.charts import style_chart
from data.demo_data import WEEKLY_HISTORY
from services.metrics import average_availability
from services.state import get_current_incidents, get_services


def render():
    services = get_services()

    st.header("Executive Overview")
    st.caption("Unified operational performance and service visibility")

    current = get_current_incidents()
    active = current[current["Status"] != "Resolved"]

    open_count = len(active)
    breached_count = len(
        active[active["SLA Status"] == "Breached"]
    )
    at_risk_count = len(
        active[active["SLA Status"] == "At Risk"]
    )

    k1, k2, k3, k4 = st.columns(4)

    k1.metric(
        "Avg Service Availability",
        f"{average_availability(services):.2f}%"
    )
    k2.metric("Open Incidents", open_count)
    k3.metric("SLA Breaches", breached_count)
    k4.metric("SLA At Risk", at_risk_count)

    st.divider()

    left, right = st.columns([1.6, 1])

    with left:
        st.subheader("Weekly Incident Volume")
        st.caption("Synthetic history, separate from the open incident register")

        fig = px.bar(
            WEEKLY_HISTORY,
            x="Day",
            y=["P1", "P2", "P3"],
            barmode="stack",
            color_discrete_map={
                "P1": "#ef4444",
                "P2": "#f59e0b",
                "P3": "#38bdf8"
            }
        )

        fig = style_chart(fig)
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Incident Severity")

        severity_data = active["Severity"].value_counts().reset_index()
        severity_data.columns = ["Severity", "Count"]

        fig = px.pie(
            severity_data,
            names="Severity",
            values="Count",
            hole=0.65,
            color="Severity",
            color_discrete_map={
                "P1": "#ef4444",
                "P2": "#f59e0b",
                "P3": "#38bdf8"
            }
        )

        fig = style_chart(fig, 350)
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Current Open Incidents")

    st.dataframe(
        active,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Executive insight: Monitor P1 incidents and breached SLAs "
        "as the highest-priority operational risks."
    )
