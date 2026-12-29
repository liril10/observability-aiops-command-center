from html import escape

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

    breached = active[active["SLA Status"] == "Breached"]
    late_jobs = jobs[jobs["SLA Result"] == "Breach"]
    status = overall_status(current, jobs)
    p1_open = int((active["Severity"] == "P1").sum())

    st.markdown(
        f'<div class="status {status.lower()}"><div class="dot"></div>'
        f'<div><b>Status {status.upper()}</b><br>{len(breached)} incident SLA '
        f'breach(es) · {len(late_jobs)} batch job(s) over SLA</div></div>',
        unsafe_allow_html=True
    )

    compliance = job_compliance(jobs)
    cards = [
        ("Incident SLA breaches", len(breached), "red" if len(breached) else "green"),
        ("Open P1 incidents", p1_open, "red" if p1_open else "green"),
        ("Batch SLA compliance", f"{compliance:.1f}%", "green" if compliance == 100 else "amber"),
        ("Avg availability", f"{average_availability(services):.2f}%", "green"),
    ]
    st.markdown(
        '<div class="kpis">'
        + "".join(f'<div class="kpi {tone}"><b>{value}</b><span>{label}</span></div>'
                  for label, value, tone in cards)
        + "</div>",
        unsafe_allow_html=True
    )

    st.subheader("Top priorities")
    priorities = top_priorities(current)

    if priorities.empty:
        st.success("No open incidents.")

    tones = {"P1": "red", "P2": "amber", "P3": "green"}
    for _, row in priorities.iterrows():
        # escape() stops typed text from being read as HTML
        text = {key: escape(str(value)) for key, value in row.items()}
        st.markdown(
            f'<div class="prio {tones.get(row["Severity"], "amber")}">'
            f'<div class="prio-top">{text["Severity"]} · {text["Application"]}</div>'
            f'<div>{text["Description"]}</div>'
            f'<div class="prio-meta">{text["Incident ID"]} · SLA: {text["SLA Status"]} '
            f'· Owner: {text["Owner"]}</div>'
            f'<div class="prio-action">→ {text["Next Action"]}</div></div>',
            unsafe_allow_html=True
        )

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
