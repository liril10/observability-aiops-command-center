import plotly.express as px
import streamlit as st

from components.charts import style_chart
from services.state import get_current_incidents


def render():
    st.header("SLA Breach Analytics")
    st.caption("Analyze SLA performance across applications and severity")

    current = get_current_incidents()
    active = current[current["Status"] != "Resolved"].copy()

    breached_data = active[
        active["SLA Status"] == "Breached"
    ]

    at_risk_data = active[
        active["SLA Status"] == "At Risk"
    ]

    compliant_data = active[
        active["SLA Status"] == "Within SLA"
    ]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Active Incidents", len(active))
    c2.metric("SLA Breaches", len(breached_data))
    c3.metric("SLA At Risk", len(at_risk_data))
    c4.metric("Within SLA", len(compliant_data))

    st.subheader("SLA Status Distribution")

    if not active.empty:

        sla_chart = (
            active["SLA Status"].value_counts().reset_index()
        )

        sla_chart.columns = ["SLA Status", "Count"]

        fig = px.pie(
            sla_chart,
            names="SLA Status",
            values="Count",
            hole=0.55,
            color="SLA Status",
            color_discrete_map={
                "Breached": "#ef4444",
                "At Risk": "#f59e0b",
                "Within SLA": "#22c55e"
            }
        )

        fig = style_chart(fig)
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("SLA Breaches by Application")

    if not breached_data.empty:

        app_breaches = (
            breached_data.groupby("Application")
            .size()
            .reset_index(name="Breaches")
        )

        fig = px.bar(
            app_breaches,
            x="Application",
            y="Breaches",
            color="Breaches",
            color_continuous_scale="Reds"
        )

        fig = style_chart(fig)
        st.plotly_chart(fig, use_container_width=True)

    else:
        st.success("No active SLA breaches.")

    st.subheader("SLA Breaches by Severity")

    if not breached_data.empty:

        severity_breaches = (
            breached_data.groupby("Severity")
            .size()
            .reset_index(name="Breaches")
        )

        fig = px.bar(
            severity_breaches,
            x="Severity",
            y="Breaches",
            color="Severity",
            color_discrete_map={
                "P1": "#ef4444",
                "P2": "#f59e0b",
                "P3": "#38bdf8"
            }
        )

        fig = style_chart(fig)
        st.plotly_chart(fig, use_container_width=True)

    else:
        st.success("No severity-based breaches identified.")

    st.subheader("Detailed SLA Exception Register")

    exceptions = active[
        active["SLA Status"].isin(["Breached", "At Risk"])
    ]

    if not exceptions.empty:

        st.dataframe(
            exceptions[
                [
                    "Incident ID", "Application", "Severity",
                    "Assigned Team", "Owner", "Age (hrs)",
                    "SLA (hrs)", "SLA Status"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download SLA Exception Report",
            data=exceptions.to_csv(index=False).encode("utf-8"),
            file_name="sla_exception_report.csv",
            mime="text/csv"
        )

    else:
        st.success("No SLA exceptions currently identified.")
