
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AIOps Command Center",
    page_icon="🖥️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# DESIGN SYSTEM — AIOPS COMMAND CENTER 2.0
# =====================================================


st.markdown("""
<style>
/* ===== AIOPS COMMAND CENTER — HIGH CONTRAST THEME ===== */

.stApp {
    background: linear-gradient(135deg, #0b1220 0%, #111c30 55%, #17243a 100%);
    color: #f8fafc !important;
    font-family: 'Inter', sans-serif;
}

.stApp, .stApp p, .stApp span, .stApp label,
.stApp li, .stApp div {
    color: inherit;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* Headings */
h1, h2, h3, h4, h5 {
    color: #f8fafc !important;
    font-weight: 700 !important;
}

p, label, .stMarkdown, .stCaption {
    color: #cbd5e1 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #080f1d !important;
    border-right: 1px solid #26364d;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p {
    color: #cbd5e1 !important;
}

[data-testid="stSidebar"] [aria-selected="true"] {
    color: #ffffff !important;
}

/* KPI cards and containers */
[data-testid="stMetric"],
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, #172943, #101d31) !important;
    border: 1px solid #334b68 !important;
    border-radius: 16px !important;
    padding: 16px !important;
}

[data-testid="stMetricLabel"] {
    color: #cbd5e1 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-size: 2rem !important;
    font-weight: 750 !important;
}

/* Inputs, dropdowns and multiselects */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea,
.stDateInput input,
[data-baseweb="select"] > div {
    background: #172943 !important;
    color: #ffffff !important;
    border: 1px solid #526985 !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #a8b8cc !important;
}

[data-baseweb="select"] *,
[data-baseweb="popover"] * {
    color: #ffffff !important;
}

[data-baseweb="popover"] ul {
    background: #172943 !important;
}

/* Buttons */
.stButton button,
.stDownloadButton button {
    background: #2563eb !important;
    color: #ffffff !important;
    border: 1px solid #3b82f6 !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: #1d4ed8 !important;
    border-color: #60a5fa !important;
}

/* Tables */
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background: #111e32 !important;
    border: 1px solid #334b68 !important;
    border-radius: 12px !important;
}

[data-testid="stDataFrame"] * {
    color: #e2e8f0 !important;
}

/* Charts */
[data-testid="stPlotlyChart"] {
    background: #111e32 !important;
    border: 1px solid #334b68 !important;
    border-radius: 14px !important;
    padding: 10px !important;
}

/* Alerts and info boxes */
[data-testid="stAlert"] {
    border-radius: 12px !important;
}

/* Dividers */
hr {
    border-color: #334155 !important;
}

/* Mobile */
@media (max-width: 768px) {
    .block-container {
        padding: 1rem 0.8rem 2rem 0.8rem;
    }
    h1 {
        font-size: 1.7rem !important;
    }
    [data-testid="stMetricValue"] {
        font-size: 1.5rem !important;
    }
}
</style>
""", unsafe_allow_html=True)
# =====================================================
# GLOBAL HEADER
# =====================================================

st.markdown("""
<div style="
background:linear-gradient(110deg,#142a45,#102039);
border:1px solid #294767;
border-radius:18px;
padding:24px 28px;
margin-bottom:20px;
">
<div style="font-size:12px;color:#38bdf8;letter-spacing:3px;font-weight:700;">
ENTERPRISE OBSERVABILITY • INTELLIGENT OPERATIONS
</div>
<div style="font-size:30px;font-weight:800;color:#f8fafc;margin-top:8px;">
🖥️ AIOps Command Center
</div>
<div style="font-size:14px;color:#a8bdd6;margin-top:6px;">
Unified visibility | Incident intelligence | Service governance | Operational excellence
</div>
</div>
""", unsafe_allow_html=True)

st.warning(
    "PORTFOLIO DEMONSTRATION — Synthetic data only. "
    "No live enterprise systems are connected."
)

# =====================================================
# SESSION STATE
# =====================================================

if "incidents" not in st.session_state:
    st.session_state.incidents = pd.DataFrame([
        {
            "Incident ID": "INC1001",
            "Application": "Payments",
            "Severity": "P1",
            "Description": "Payment batch processing failure",
            "Age (hrs)": 2.5,
            "SLA (hrs)": 1.0,
            "Status": "In Progress",
            "Assigned Team": "L2 Application Support",
            "Owner": "Rahul",
            "Resolution Notes": ""
        },
        {
            "Incident ID": "INC1002",
            "Application": "Customer Data",
            "Severity": "P2",
            "Description": "Customer synchronization delay",
            "Age (hrs)": 1.2,
            "SLA (hrs)": 4.0,
            "Status": "Assigned",
            "Assigned Team": "L2 Application Support",
            "Owner": "Amit",
            "Resolution Notes": ""
        },
        {
            "Incident ID": "INC1003",
            "Application": "Risk Engine",
            "Severity": "P1",
            "Description": "Risk calculation job failure",
            "Age (hrs)": 3.0,
            "SLA (hrs)": 1.0,
            "Status": "New",
            "Assigned Team": "L3 Application Support",
            "Owner": "Unassigned",
            "Resolution Notes": ""
        },
        {
            "Incident ID": "INC1004",
            "Application": "Reporting",
            "Severity": "P3",
            "Description": "Delayed report generation",
            "Age (hrs)": 0.5,
            "SLA (hrs)": 8.0,
            "Status": "Resolved",
            "Assigned Team": "L2 Application Support",
            "Owner": "Neha",
            "Resolution Notes": "Report successfully regenerated."
        },
        {
            "Incident ID": "INC1005",
            "Application": "Infrastructure",
            "Severity": "P2",
            "Description": "Infrastructure performance degradation",
            "Age (hrs)": 2.0,
            "SLA (hrs)": 4.0,
            "Status": "In Progress",
            "Assigned Team": "Infrastructure",
            "Owner": "Vikram",
            "Resolution Notes": ""
        }
    ])

if "audit_log" not in st.session_state:
    st.session_state.audit_log = []

if "handover_details" not in st.session_state:
    st.session_state.handover_details = None

# =====================================================
# SYNTHETIC DATA
# =====================================================

incidents_weekly = pd.DataFrame({
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "P1": [2, 1, 3, 1, 2, 1, 0],
    "P2": [8, 6, 9, 7, 5, 4, 3],
    "P3": [15, 12, 18, 14, 13, 9, 8]
})

jobs = pd.DataFrame({
    "Job": [
        "FIN_DAILY_LOAD", "CUSTOMER_SYNC", "RISK_CALC",
        "PAYMENT_BATCH", "REG_REPORT", "DATA_ARCHIVE"
    ],
    "Application": [
        "Finance", "Customer", "Risk",
        "Payments", "Compliance", "Infrastructure"
    ],
    "Status": [
        "Success", "Success", "Delayed",
        "Failed", "Success", "Running"
    ],
    "Duration (min)": [24, 18, 52, 67, 31, 12],
    "SLA (min)": [30, 25, 40, 45, 40, 60]
})

jobs["SLA Result"] = jobs.apply(
    lambda row: "Breach"
    if row["Duration (min)"] > row["SLA (min)"]
    else "Within SLA",
    axis=1
)

services = pd.DataFrame({
    "Service": [
        "Payments", "Customer Data", "Risk Engine",
        "Reporting", "Core Banking"
    ],
    "Availability (%)": [99.95, 99.82, 99.60, 99.91, 99.98],
    "Health": [
        "Healthy", "Healthy", "Degraded",
        "Healthy", "Healthy"
    ]
})

# =====================================================
# CALCULATION FUNCTIONS
# =====================================================

def calculate_sla(row):
    if row["Status"] == "Resolved":
        return "Resolved"

    if row["Age (hrs)"] >= row["SLA (hrs)"]:
        return "Breached"

    if row["Age (hrs)"] >= row["SLA (hrs)"] * 0.75:
        return "At Risk"

    return "Within SLA"


def get_current_incidents():
    data = st.session_state.incidents.copy()
    data["SLA Status"] = data.apply(calculate_sla, axis=1)
    return data


def style_chart(fig, height=350):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111e32",
        plot_bgcolor="#111e32",
        font=dict(color="#dbeafe", family="Inter"),
        height=height,
        margin=dict(l=20, r=20, t=35, b=20),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#cbd5e1")
        )
    )
    fig.update_xaxes(
        gridcolor="#263b59",
        zerolinecolor="#263b59"
    )
    fig.update_yaxes(
        gridcolor="#263b59",
        zerolinecolor="#263b59"
    )
    return fig


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.markdown("""
<div style="padding:10px 0 18px 0;">
<div style="font-size:11px;color:#38bdf8;letter-spacing:2px;">
OPERATIONS PLATFORM
</div>
<div style="font-size:23px;font-weight:800;color:white;">
AIOps Center
</div>
<div style="font-size:11px;color:#829ab8;">
PORTFOLIO EDITION 2.0
</div>
</div>
""", unsafe_allow_html=True)

views = [
    "Executive Overview",
    "Incident Intelligence",
    "Batch & AutoSys SLAs",
    "Service Health",
    "Risk & Automation",
    "Management Dashboard",
    "Shift Handover",
    "SLA Breach Analytics"
]

view = st.sidebar.radio(
    "NAVIGATION",
    views
)

st.sidebar.divider()

st.sidebar.markdown("""
**PLATFORM STATUS**

🟢 Demo environment active

🔵 Synthetic data enabled

⚪ Enterprise integrations planned
""")

st.sidebar.caption(
    "Designed by Liril Sharma | IT Operations & Transformation"
)

# =====================================================
# EXECUTIVE OVERVIEW
# =====================================================

if view == "Executive Overview":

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

    k1.metric("Service Availability", "99.92%", "+0.12%")
    k2.metric("Open Incidents", open_count)
    k3.metric("SLA Breaches", breached_count)
    k4.metric("SLA At Risk", at_risk_count)

    st.divider()

    left, right = st.columns([1.6, 1])

    with left:
        st.subheader("Weekly Incident Volume")

        fig = px.bar(
            incidents_weekly,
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

# =====================================================
# INCIDENT INTELLIGENCE
# =====================================================

elif view == "Incident Intelligence":

    st.header("Incident Intelligence")
    st.caption("Incident triage, lifecycle, ownership and SLA intelligence")

    current = st.session_state.incidents
    incident_ids = current["Incident ID"].tolist()

    selected_id = st.selectbox(
        "Select an incident",
        incident_ids
    )

    selected_index = current.index[
        current["Incident ID"] == selected_id
    ][0]

    incident = current.loc[selected_index]
    sla_status = calculate_sla(incident)

    st.subheader(
        f"{incident['Incident ID']} — {incident['Application']}"
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Severity", incident["Severity"])
    c2.metric("Incident Age", f"{incident['Age (hrs)']} hrs")
    c3.metric("SLA Target", f"{incident['SLA (hrs)']} hrs")
    c4.metric("SLA Status", sla_status)

    if sla_status == "Breached":
        st.error("SLA BREACH — Escalation review required.")
    elif sla_status == "At Risk":
        st.warning("SLA AT RISK — Immediate attention recommended.")
    elif sla_status == "Resolved":
        st.success("Incident resolved.")
    else:
        st.success("Incident currently within SLA.")

    st.subheader("Incident Description")
    st.info(incident["Description"])

    st.subheader("Incident Lifecycle & Ownership")

    with st.form("incident_update_form"):

        status_options = [
            "New", "Assigned", "In Progress", "Resolved"
        ]

        new_status = st.selectbox(
            "Update incident status",
            status_options,
            index=status_options.index(incident["Status"])
        )

        teams = [
            "L1 Service Desk",
            "L2 Application Support",
            "L3 Application Support",
            "DBA Team",
            "Infrastructure"
        ]

        team_index = (
            teams.index(incident["Assigned Team"])
            if incident["Assigned Team"] in teams
            else 1
        )

        new_team = st.selectbox(
            "Assigned team",
            teams,
            index=team_index
        )

        new_owner = st.text_input(
            "Incident owner",
            value=incident["Owner"]
        )

        resolution_notes = st.text_area(
            "Resolution / Investigation Notes",
            value=incident["Resolution Notes"]
        )

        submitted = st.form_submit_button(
            "Save Incident Update"
        )

        if submitted:

            old_values = {
                "Status": incident["Status"],
                "Assigned Team": incident["Assigned Team"],
                "Owner": incident["Owner"],
                "Resolution Notes": incident["Resolution Notes"]
            }

            new_values = {
                "Status": new_status,
                "Assigned Team": new_team,
                "Owner": new_owner,
                "Resolution Notes": resolution_notes
            }

            changes = []

            for field in old_values:
                if old_values[field] != new_values[field]:
                    changes.append(
                        f"{field}: {old_values[field]} → {new_values[field]}"
                    )

            for field, value in new_values.items():
                st.session_state.incidents.at[
                    selected_index, field
                ] = value

            if changes:
                st.session_state.audit_log.append({
                    "Timestamp": datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    ),
                    "Incident ID": selected_id,
                    "Updated By": "Demo User",
                    "Changes": " | ".join(changes)
                })

            st.success("Incident updated successfully.")
            st.rerun()

    st.divider()

    st.subheader("SLA & Escalation Assessment")

    if sla_status == "Breached":
        st.error(
            "HIGH: SLA breached. Notify the service manager "
            "and review recovery actions."
        )
    elif sla_status == "At Risk":
        st.warning(
            "MEDIUM: SLA approaching breach. Review progress "
            "and confirm ownership."
        )
    elif sla_status == "Resolved":
        st.success("No active SLA escalation required.")
    else:
        st.info("NORMAL: Continue monitoring.")

    if incident["Severity"] == "P1" and incident["Status"] != "Resolved":
        st.error(
            "P1 PRIORITY: Immediate technical review and "
            "stakeholder communication recommended."
        )

    st.subheader("Recommended Troubleshooting / Next Action")

    recommendations = {
        "Payments": (
            "Initiate a technical bridge. Review application logs, "
            "validate upstream dependencies and engage the DBA team "
            "if database errors are identified."
        ),
        "Customer Data": (
            "Check synchronization queues, upstream availability "
            "and failed transaction records."
        ),
        "Risk Engine": (
            "Validate predecessor jobs, input data availability "
            "and application processing logs."
        ),
        "Reporting": (
            "Review scheduler execution, report dependencies "
            "and output generation."
        ),
        "Infrastructure": (
            "Check CPU, memory, disk utilization, network health "
            "and infrastructure alerts."
        )
    }

    st.warning(
        recommendations.get(
            incident["Application"],
            "Review application logs and validate dependencies."
        )
    )

    st.subheader("Suggested Management Actions")

    actions = [
        "Confirm incident ownership and business impact.",
        "Validate troubleshooting progress and evidence.",
        "Check SLA timelines and escalation requirements.",
        "Document investigation and stakeholder updates.",
        "Complete root cause analysis for recurring issues."
    ]

    for i, action in enumerate(actions, 1):
        st.write(f"{i}. {action}")

    st.divider()
    st.subheader("Incident Audit Trail")

    audit = pd.DataFrame(st.session_state.audit_log)

    if not audit.empty:

        incident_audit = audit[
            audit["Incident ID"] == selected_id
        ].sort_values("Timestamp", ascending=False)

        if not incident_audit.empty:
            st.dataframe(
                incident_audit,
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("No updates recorded for this incident yet.")

        st.download_button(
            "Download Complete Audit History",
            data=audit.to_csv(index=False).encode("utf-8"),
            file_name="incident_audit_history.csv",
            mime="text/csv"
        )

    else:
        st.info("No audit events recorded yet.")

    st.subheader("Incident Register")

    updated = get_current_incidents()

    st.dataframe(
        updated,
        use_container_width=True,
        hide_index=True
    )

# =====================================================
# BATCH & AUTOSYS SLA GOVERNANCE
# =====================================================

elif view == "Batch & AutoSys SLAs":

    st.header("Batch Operations & SLA Governance")
    st.caption("Illustrative enterprise workload monitoring")

    total = len(jobs)
    breaches = len(jobs[jobs["SLA Result"] == "Breach"])

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Jobs", total)
    c2.metric("SLA Breaches", breaches)
    c3.metric(
        "SLA Compliance",
        f"{((total - breaches) / total * 100):.1f}%"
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

# =====================================================
# SERVICE HEALTH
# =====================================================

elif view == "Service Health":

    st.header("Application & Platform Health")
    st.caption("Illustrative service availability indicators")

    for _, row in services.iterrows():

        st.write(f"**{row['Service']}** — {row['Health']}")

        st.progress(
            float(row["Availability (%)"]) / 100
        )

        st.caption(
            f"Availability: {row['Availability (%)']}%"
        )

    st.subheader("Service Health Register")

    st.dataframe(
        services,
        use_container_width=True,
        hide_index=True
    )

# =====================================================
# RISK & AUTOMATION
# =====================================================

elif view == "Risk & Automation":

    st.header("Operational Risk & Automation")

    risks = pd.DataFrame({
        "Risk": [
            "Recurring batch failures",
            "Delayed incident resolution",
            "Manual shift handovers",
            "Knowledge concentration"
        ],
        "Priority": [
            "High", "High", "Medium", "Medium"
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

    roadmap = [
        ("01", "DETECT", "Centralize service, incident and batch alerts."),
        ("02", "ANALYZE", "Identify recurring patterns and likely root causes."),
        ("03", "PRIORITIZE", "Use business impact and SLA risk."),
        ("04", "RESOLVE", "Recommend actions and automate repeatable tasks."),
        ("05", "IMPROVE", "Track MTTR, SLA compliance and recurring incidents.")
    ]

    for number, stage, description in roadmap:
        st.markdown(
            f"""
            <div style="
            background:#14243a;
            border:1px solid #294767;
            border-radius:12px;
            padding:15px;
            margin-bottom:10px;">
            <span style="color:#38bdf8;font-weight:800;">{number}</span>
            <span style="color:#f8fafc;font-weight:800;margin-left:12px;">
            {stage}</span>
            <div style="color:#a8bdd6;margin-top:6px;">
            {description}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

# =====================================================
# MANAGEMENT DASHBOARD
# =====================================================

elif view == "Management Dashboard":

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

# =====================================================
# SHIFT HANDOVER
# =====================================================

elif view == "Shift Handover":

    st.header("Shift Handover Report")
    st.caption("Structured operational handover for incoming support teams")

    current = get_current_incidents()
    active = current[current["Status"] != "Resolved"].copy()

    p1_count = len(active[active["Severity"] == "P1"])
    p2_count = len(active[active["Severity"] == "P2"])
    breached = len(active[active["SLA Status"] == "Breached"])
    at_risk = len(active[active["SLA Status"] == "At Risk"])

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Open Incidents", len(active))
    c2.metric("P1 Incidents", p1_count)
    c3.metric("SLA Breaches", breached)
    c4.metric("SLA At Risk", at_risk)

    st.subheader("Handover Details")

    with st.form("handover_form"):

        outgoing_shift = st.selectbox(
            "Outgoing Shift",
            ["Morning", "General", "Evening", "Night"]
        )

        incoming_shift = st.selectbox(
            "Incoming Shift",
            ["Morning", "General", "Evening", "Night"]
        )

        outgoing_lead = st.text_input("Outgoing Shift Lead")
        incoming_lead = st.text_input("Incoming Shift Lead")

        handover_notes = st.text_area(
            "General Handover Notes",
            placeholder="Enter pending activities, dependencies, risks and updates..."
        )

        handover_submitted = st.form_submit_button("Generate Handover")

    if handover_submitted:

        st.session_state.handover_details = {
            "Outgoing Shift": outgoing_shift,
            "Incoming Shift": incoming_shift,
            "Outgoing Lead": outgoing_lead,
            "Incoming Lead": incoming_lead,
            "Handover Notes": handover_notes,
            "Generated At": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    st.divider()
    st.subheader("Open Incident Handover Register")

    if not active.empty:

        handover_columns = [
            "Incident ID", "Application", "Severity",
            "Description", "Assigned Team", "Owner",
            "Status", "Age (hrs)", "SLA (hrs)",
            "SLA Status", "Resolution Notes"
        ]

        st.dataframe(
            active[handover_columns],
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Open Incident Handover CSV",
            data=active[handover_columns].to_csv(index=False).encode("utf-8"),
            file_name="shift_handover_incidents.csv",
            mime="text/csv"
        )

    else:
        st.success("No open incidents to hand over.")

    if st.session_state.handover_details:

        details = st.session_state.handover_details

        st.subheader("Generated Handover Summary")

        st.write(f"**Generated:** {details['Generated At']}")
        st.write(
            f"**Shift:** {details['Outgoing Shift']} → "
            f"{details['Incoming Shift']}"
        )
        st.write(
            f"**Shift Leads:** {details['Outgoing Lead']} → "
            f"{details['Incoming Lead']}"
        )

        st.info(
            details["Handover Notes"]
            if details["Handover Notes"]
            else "No additional handover notes provided."
        )

        summary_lines = [
            "IT OPERATIONS - SHIFT HANDOVER",
            f"Generated: {details['Generated At']}",
            f"Outgoing Shift: {details['Outgoing Shift']}",
            f"Incoming Shift: {details['Incoming Shift']}",
            f"Outgoing Lead: {details['Outgoing Lead']}",
            f"Incoming Lead: {details['Incoming Lead']}",
            "",
            f"Open Incidents: {len(active)}",
            f"P1 Incidents: {p1_count}",
            f"P2 Incidents: {p2_count}",
            f"SLA Breaches: {breached}",
            f"SLA At Risk: {at_risk}",
            "",
            "HANDOVER NOTES",
            details["Handover Notes"]
        ]

        st.download_button(
            "Download Handover Summary",
            data="\n".join(summary_lines),
            file_name="shift_handover_summary.txt",
            mime="text/plain"
        )

# =====================================================
# SLA BREACH ANALYTICS
# =====================================================

elif view == "SLA Breach Analytics":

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

# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown("""
<div style="
text-align:center;
padding:18px;
color:#829ab8;
font-size:12px;
">
Designed by Liril Sharma | IT Operations & Transformation Leadership
<br>
AIOps Portfolio Demonstration | Synthetic Data Environment
</div>
""", unsafe_allow_html=True)
