
import streamlit as st
import pandas as pd
import plotly.express as px

# =========================================================
# PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="AIOps Command Center",
    page_icon="🖥️",
    layout="wide"
)

# =========================================================
# DESIGN
# =========================================================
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
    "CONCEPTUAL PROTOTYPE — All displayed operational data "
    "is synthetic and illustrative. No live enterprise systems "
    "are connected."
)

# =========================================================
# SYNTHETIC DATA
# =========================================================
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
    lambda row: (
        "Breach"
        if row["Duration (min)"] > row["SLA (min)"]
        else "Within SLA"
    ),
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

# =========================================================
# INCIDENT REGISTER
# =========================================================
incident_data = pd.DataFrame([
    {
        "Incident ID": "INC1001",
        "Application": "Payments",
        "Severity": "P1",
        "Status": "In Progress",
        "Age (hrs)": 2.5,
        "Assigned Team": "L2 Application Support",
        "Description": "Payment batch processing failure",
        "SLA (hrs)": 1,
        "Recommendation": (
            "Initiate a technical bridge. Review application logs, "
            "validate upstream dependencies and engage the DBA team "
            "if database errors are identified."
        )
    },
    {
        "Incident ID": "INC1002",
        "Application": "Risk Engine",
        "Severity": "P2",
        "Status": "Open",
        "Age (hrs)": 5,
        "Assigned Team": "L2 Application Support",
        "Description": "Risk calculation job delayed",
        "SLA (hrs)": 8,
        "Recommendation": (
            "Check predecessor job completion, input file availability "
            "and batch execution logs."
        )
    },
    {
        "Incident ID": "INC1003",
        "Application": "Customer Data",
        "Severity": "P2",
        "Status": "In Progress",
        "Age (hrs)": 11,
        "Assigned Team": "Data Control Team",
        "Description": "Customer synchronization delay",
        "SLA (hrs)": 8,
        "Recommendation": (
            "Validate source data arrival, record counts, interface "
            "status and downstream dependencies."
        )
    },
    {
        "Incident ID": "INC1004",
        "Application": "Finance",
        "Severity": "P3",
        "Status": "Open",
        "Age (hrs)": 3,
        "Assigned Team": "L2 Application Support",
        "Description": "Daily finance report discrepancy",
        "SLA (hrs)": 24,
        "Recommendation": (
            "Compare source and target record counts, check "
            "transformation logs and validate report parameters."
        )
    },
    {
        "Incident ID": "INC1005",
        "Application": "Infrastructure",
        "Severity": "P1",
        "Status": "In Progress",
        "Age (hrs)": 1.5,
        "Assigned Team": "Infrastructure Team",
        "Description": "Application server resource utilization high",
        "SLA (hrs)": 1,
        "Recommendation": (
            "Review CPU, memory, disk and process utilization. "
            "Engage the infrastructure team and assess service impact."
        )
    },
    {
        "Incident ID": "INC1006",
        "Application": "Compliance",
        "Severity": "P3",
        "Status": "Resolved",
        "Age (hrs)": 6,
        "Assigned Team": "L2 Application Support",
        "Description": "Compliance report generation delayed",
        "SLA (hrs)": 24,
        "Recommendation": (
            "Validate report completion, confirm output availability "
            "and document the resolution."
        )
    },
    {
        "Incident ID": "INC1007",
        "Application": "Payments",
        "Severity": "P2",
        "Status": "Open",
        "Age (hrs)": 9,
        "Assigned Team": "Incident Management",
        "Description": "Recurring payment interface failure",
        "SLA (hrs)": 8,
        "Recommendation": (
            "Review previous incidents, identify recurring error "
            "patterns and initiate root cause analysis."
        )
    }
])

incident_data["SLA Result"] = incident_data.apply(
    lambda row: (
        "Breach"
        if row["Age (hrs)"] > row["SLA (hrs)"]
        else "Within SLA"
    ),
    axis=1
)

incident_data["Priority"] = incident_data["Severity"].map({
    "P1": "Critical",
    "P2": "High",
    "P3": "Medium"
})

# =========================================================
# SIDEBAR NAVIGATION
# =========================================================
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

# =========================================================
# EXECUTIVE OVERVIEW
# =========================================================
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

# =========================================================
# INCIDENT INTELLIGENCE
# =========================================================
elif view == "Incident Intelligence":

    st.header("Incident Intelligence")
    st.caption(
        "Centralized incident monitoring, SLA tracking "
        "and resolution recommendations"
    )

    open_count = len(
        incident_data[
            incident_data["Status"] != "Resolved"
        ]
    )

    p1_count = len(
        incident_data[
            incident_data["Severity"] == "P1"
        ]
    )

    breach_count = len(
        incident_data[
            incident_data["SLA Result"] == "Breach"
        ]
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Incidents", len(incident_data))
    c2.metric("Open Incidents", open_count)
    c3.metric("P1 Critical", p1_count)
    c4.metric("SLA Breaches", breach_count)

    st.divider()

    # INCIDENT FILTERS
    st.subheader("Incident Filters")

    f1, f2, f3 = st.columns(3)

    with f1:
        severity_filter = st.multiselect(
            "Severity",
            ["P1", "P2", "P3"],
            default=["P1", "P2", "P3"]
        )

    with f2:
        status_filter = st.multiselect(
            "Status",
            ["Open", "In Progress", "Resolved"],
            default=["Open", "In Progress", "Resolved"]
        )

    with f3:
        application_filter = st.multiselect(
            "Application",
            sorted(incident_data["Application"].unique()),
            default=sorted(incident_data["Application"].unique())
        )

    filtered_incidents = incident_data[
        incident_data["Severity"].isin(severity_filter)
        & incident_data["Status"].isin(status_filter)
        & incident_data["Application"].isin(application_filter)
    ]

    # INCIDENT TABLE
    st.subheader("Incident Register")

    display_columns = [
        "Incident ID",
        "Application",
        "Severity",
        "Priority",
        "Status",
        "Age (hrs)",
        "Assigned Team",
        "SLA Result"
    ]

    st.dataframe(
        filtered_incidents[display_columns],
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "SLA status is calculated using illustrative incident "
        "age and sample SLA thresholds."
    )

    st.divider()

    # INCIDENT DETAIL
    st.subheader("Incident Analysis & Resolution Guidance")

    if not filtered_incidents.empty:

        selected_incident = st.selectbox(
            "Select an incident",
            filtered_incidents["Incident ID"].tolist()
        )

        record = incident_data[
            incident_data["Incident ID"] == selected_incident
        ].iloc[0]

        st.markdown(
            f"### {record['Incident ID']} — {record['Application']}"
        )

        a1, a2, a3 = st.columns(3)

        a1.metric("Severity", record["Severity"])
        a2.metric("Incident Age", f"{record['Age (hrs)']} hrs")
        a3.metric("SLA", f"{record['SLA (hrs)']} hrs")

        st.write("**Incident Description**")
        st.info(record["Description"])

        st.write("**Assigned Team**")
        st.write(record["Assigned Team"])

        if record["SLA Result"] == "Breach":
            st.error(
                "SLA breach detected — escalation review required."
            )
        else:
            st.success(
                "Incident currently within the sample SLA threshold."
            )

        st.write("**Recommended Troubleshooting / Next Action**")
        st.warning(record["Recommendation"])

        st.write("**Suggested Management Actions**")

        st.markdown("""
        1. Confirm incident ownership and business impact.
        2. Validate troubleshooting progress and evidence.
        3. Check SLA timelines and escalation requirements.
        4. Document investigation and stakeholder updates.
        5. Complete root cause analysis for recurring issues.
        """)

    else:
        st.info(
            "No incidents match the selected filters. "
            "Change your filters to view incidents."
        )

    st.divider()

    # SEVERITY DISTRIBUTION
    st.subheader("Incident Severity Distribution")

    severity_chart = (
        incident_data.groupby("Severity")
        .size()
        .reset_index(name="Incident Count")
    )

    fig = px.pie(
        severity_chart,
        names="Severity",
        values="Incident Count",
        color="Severity",
        color_discrete_map={
            "P1": "#ef4444",
            "P2": "#f59e0b",
            "P3": "#38bdf8"
        },
        hole=0.45
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1220"
    )

    st.plotly_chart(fig, use_container_width=True)

# =========================================================
# BATCH OPERATIONS & AUTOSYS SLAs
# =========================================================
elif view == "Batch & AutoSys SLAs":

    st.header("Batch Operations & SLA Governance")
    st.caption("Illustrative enterprise workload monitoring")

    total = len(jobs)

    breaches = len(
        jobs[jobs["SLA Result"] == "Breach"]
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Jobs", total)
    c2.metric("SLA Breaches", breaches)

    c3.metric(
        "SLA Compliance",
        f"{((total - breaches) / total * 100):.1f}%"
        if total else "N/A"
    )

    st.subheader("Job Execution Monitor")

    status_filter = st.multiselect(
        "Filter by job status",
        jobs["Status"].unique(),
        default=list(jobs["Status"].unique())
    )

    filtered_jobs = jobs[
        jobs["Status"].isin(status_filter)
    ]

    st.dataframe(
        filtered_jobs,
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

    # JOB RECOMMENDATIONS
    st.subheader("AI-Assisted Job Recommendations")

    recommendations = {
        "RISK_CALC": (
            "High",
            "Check predecessor dependencies and upstream data availability."
        ),
        "PAYMENT_BATCH": (
            "Critical",
            "Investigate job logs, validate input data and assess rerun safety."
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

# =========================================================
# SERVICE HEALTH
# =========================================================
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

# =========================================================
# RISK & AUTOMATION
# =========================================================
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

# =========================================================
# FOOTER
# =========================================================
st.divider()

st.caption(
    "Designed by Liril Sharma | IT Operations & Transformation "
    "Leadership | Portfolio Demonstration"
)
