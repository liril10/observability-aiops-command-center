
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="AIOps Command Center",
    page_icon="🖥️",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background-color: #0b1220;
    color: #e5e7eb;
}
[data-testid="stMetric"] {
    background: #17243a;
    border: 1px solid #263b59;
    padding: 18px;
    border-radius: 12px;
}
h1, h2, h3 {
    color: #eaf2ff;
}
</style>
""", unsafe_allow_html=True)

st.title("🖥️ IT Operations | AIOps Command Center")
st.caption("OBSERVABILITY • INCIDENT INTELLIGENCE • SERVICE GOVERNANCE")

st.warning(
    "CONCEPTUAL PROTOTYPE — All displayed operational data is "
    "synthetic and illustrative. No live enterprise systems are connected."
)

# ---------- SYNTHETIC DATA ----------

incidents = pd.DataFrame({
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "P1": [2, 1, 3, 1, 2, 1, 0],
    "P2": [8, 6, 9, 7, 5, 4, 3],
    "P3": [15, 12, 18, 14, 13, 9, 8]
})

jobs = pd.DataFrame({
    "Job": [
        "FIN_DAILY_LOAD",
        "CUSTOMER_SYNC",
        "RISK_CALC",
        "PAYMENT_BATCH",
        "REG_REPORT",
        "DATA_ARCHIVE"
    ],
    "Application": [
        "Finance",
        "Customer",
        "Risk",
        "Payments",
        "Compliance",
        "Infrastructure"
    ],
    "Status": [
        "Success",
        "Success",
        "Delayed",
        "Failed",
        "Success",
        "Running"
    ],
    "Duration (min)": [24, 18, 52, 67, 31, 12],
    "SLA (min)": [30, 25, 40, 45, 40, 60]
})

jobs["SLA Result"] = jobs.apply(
    lambda x: "Breach"
    if x["Duration (min)"] > x["SLA (min)"]
    else "Within SLA",
    axis=1
)

services = pd.DataFrame({
    "Service": [
        "Payments",
        "Customer Data",
        "Risk Engine",
        "Reporting",
        "Core Banking"
    ],
    "Availability (%)": [
        99.95, 99.82, 99.60, 99.91, 99.98
    ],
    "Health": [
        "Healthy",
        "Healthy",
        "Degraded",
        "Healthy",
        "Healthy"
    ]
})

# ---------- SIDEBAR ----------

st.sidebar.title("Command Center")

view = st.sidebar.radio(
    "Select operational view",
    [
        "Executive Overview",
        "Incident Intelligence",
        "Batch & AutoSys SLAs",
        "Service Health",
        "Risk & Automation"
    ]
)

st.sidebar.caption("Demo environment | Synthetic data")

# ---------- EXECUTIVE OVERVIEW ----------

if view == "Executive Overview":

    st.header("Executive Overview")
    st.caption("Illustrative operational performance snapshot")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Service Availability", "99.92%", "+0.12%")
    c2.metric("Open Incidents", "24", "-8")
    c3.metric("Mean Time to Resolve", "42 min", "-11 min")
    c4.metric("Batch SLA Compliance", "83.3%", "+4.2%")

    st.subheader("Incident Volume — Weekly")

    fig = px.bar(
        incidents,
        x="Day",
        y=["P1", "P2", "P3"],
        barmode="stack",
        color_discrete_sequence=[
            "#ef4444",
            "#f59e0b",
            "#38bdf8"
        ]
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1220",
        plot_bgcolor="#0b1220",
        legend_title="Severity"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Service Health")
    st.dataframe(
        services,
        use_container_width=True,
        hide_index=True
    )

# ---------- INCIDENT INTELLIGENCE ----------

elif view == "Incident Intelligence":

    st.header("Incident Intelligence")
    st.caption("Severity analysis and incident management")

    c1, c2, c3 = st.columns(3)

    c1.metric("P1 Critical", "2")
    c2.metric("P2 High", "7")
    c3.metric("P3 Medium", "15")

    fig = px.line(
        incidents,
        x="Day",
        y=["P1", "P2", "P3"],
        markers=True,
        color_discrete_sequence=[
            "#ef4444",
            "#f59e0b",
            "#38bdf8"
        ]
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1220",
        plot_bgcolor="#0b1220"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Operational Priorities")

    st.info(
        "Prioritize critical incidents, identify repeat failures, "
        "and review aging tickets."
    )

    st.write(
        "**Recommended management focus:** Root cause analysis, "
        "ownership, escalation discipline and reduction of repeat incidents."
    )

    st.subheader("Incident Management Recommendations")

    incident_actions = pd.DataFrame({
        "Severity": ["P1", "P2", "P3"],
        "Priority": ["Critical", "High", "Medium"],
        "Recommended Action": [
            "Immediate escalation and technical bridge",
            "Assign resolver group and track SLA",
            "Monitor ticket aging and resolution progress"
        ]
    })

    st.dataframe(
        incident_actions,
        use_container_width=True,
        hide_index=True
    )

# ---------- BATCH OPERATIONS ----------

elif view == "Batch & AutoSys SLAs":

    st.header("Batch Operations & SLA Governance")
    st.caption("Illustrative enterprise workload monitoring")

    total = len(jobs)
    breaches = len(jobs[jobs["SLA Result"] == "Breach"])

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Jobs", total)
    c2.metric("SLA Breaches", breaches)

    compliance = (
        ((total - breaches) / total) * 100
        if total else 0
    )

    c3.metric("SLA Compliance", f"{compliance:.1f}%")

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
        color_discrete_sequence=[
            "#38bdf8",
            "#f59e0b"
        ]
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1220",
        plot_bgcolor="#0b1220"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ---------- AI-ASSISTED JOB RECOMMENDATIONS ----------

    st.subheader("AI-Assisted Job Recommendations")

    recommendations = {
        "RISK_CALC": (
            "High",
            "Check predecessor job dependencies and upstream data availability."
        ),
        "PAYMENT_BATCH": (
            "Critical",
            "Investigate job logs, validate input data, and assess rerun safety."
        ),
        "DATA_ARCHIVE": (
            "Medium",
            "Monitor execution and verify completion within the SLA window."
        )
    }

    advice = jobs.copy()

    advice["Risk Level"] = advice["Job"].map(
        lambda job: recommendations.get(
            job,
            ("Normal", "No immediate action required.")
        )[0]
    )

    advice["Recommended Action"] = advice["Job"].map(
        lambda job: recommendations.get(
            job,
            ("Normal", "No immediate action required.")
        )[1]
    )

    st.dataframe(
        advice,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Rule-based recommendations using synthetic demo data. "
        "No production jobs are executed."
    )

# ---------- SERVICE HEALTH ----------

elif view == "Service Health":

    st.header("Application & Platform Health")
    st.caption("Illustrative service availability indicators")

    for _, row in services.iterrows():

        st.write(
            f"**{row['Service']}** — {row['Health']}"
        )

        st.progress(
            float(row["Availability (%)"]) / 100
        )

        st.caption(
            f"Availability: {row['Availability (%)']}%"
        )

# ---------- RISK & AUTOMATION ----------

elif view == "Risk & Automation":

    st.header("Operational Risk & Automation")

    st.caption(
        "Improvement opportunities identified from "
        "illustrative operational patterns"
    )

    risks = pd.DataFrame({
        "Risk": [
            "Recurring batch failures",
            "Delayed incident resolution",
            "Manual shift handovers",
            "Knowledge concentration"
        ],
        "Priority": [
            "High",
            "High",
            "Medium",
            "Medium"
        ],
        "Proposed Action": [
            "Automate pre-run validation and failure alerts",
            "Introduce incident aging and escalation triggers",
            "Standardize handover checklists and ownership",
            "Build module-wise knowledge articles and cross-training"
        ]
    })

    st.dataframe(
        risks,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("AIOps Improvement Roadmap")

    st.markdown("""
    1. **Detect:** Centralize service, incident and batch alerts.
    2. **Analyze:** Identify recurring patterns and likely root causes.
    3. **Prioritize:** Use business impact and SLA risk.
    4. **Resolve:** Recommend actions and automate repeatable tasks.
    5. **Improve:** Track MTTR, SLA compliance and recurring incidents.
    """)

# ---------- FOOTER ----------

st.divider()

st.caption(
    "Designed by Liril Sharma | IT Operations & Transformation "
    "Leadership | Portfolio Demonstration"
)
