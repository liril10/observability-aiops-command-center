import plotly.express as px
import streamlit as st

from components.charts import style_chart
from data.demo_data import WEEKLY_HISTORY
from services.metrics import average_availability, job_compliance
from services.priorities import overall_status, top_priorities
from services.state import get_current_incidents, get_jobs, get_services


def render():
    services = get_services()
    jobs = get_jobs()
    current = get_current_incidents()
    active = current[current["Status"] != "Resolved"]

    st.header("Executive Command Center")
    st.caption("What needs attention now. Rule-based, synthetic data.")

    breached = active[active["SLA Status"] == "Breached"]
    late_jobs = jobs[jobs["SLA Result"] == "Breach"]
    status = overall_status(current, jobs)
    summary = (
        f"Status {status.upper()}: {len(breached)} incident SLA breach(es), "
        f"{len(late_jobs)} batch job(s) over SLA."
    )
    show = {"Red": st.error, "Amber": st.warning, "Green": st.success}[status]
    show(summary)

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Incident SLA Breaches", len(breached))
    k2.metric("Open P1 Incidents", int((active["Severity"] == "P1").sum()))
    k3.metric("Batch SLA Compliance", f"{job_compliance(jobs):.1f}%")
    k4.metric("Avg Service Availability", f"{average_availability(services):.2f}%")

    st.subheader("Top Priorities")
    priorities = top_priorities(current)

    if priorities.empty:
        st.success("No open incidents.")

    for _, row in priorities.iterrows():
        with st.container(border=True):
            st.markdown(f"**{row['Severity']} · {row['Application']}** ({row['Incident ID']})")
            st.write(row["Description"])
            st.write(f"SLA: {row['SLA Status']} · Owner: {row['Owner']}")
            st.markdown(f"**Next action:** {row['Next Action']}")

    if not late_jobs.empty:
        st.write("**Batch jobs over SLA:** " + ", ".join(late_jobs["Job"]))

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
