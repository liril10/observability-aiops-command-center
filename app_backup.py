
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AIOps Command Center",
    page_icon="🖥️",
    layout="wide"
)

# =====================================================
# DESIGN
# =====================================================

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
    "CONCEPTUAL PROTOTYPE — Synthetic demonstration data only. "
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
# INCIDENT CALCULATIONS
# =====================================================

def calculate_sla(row):
    if row["Status"] == "Resolved":
        return "Resolved"

    if row["Age (hrs)"] >= row["SLA (hrs)"]:
        return "Breached"

    if row["Age (hrs)"] >= row["SLA (hrs)"] * 0.75:
        return "At Risk"

    return "Within SLA"


incidents = st.session_state.incidents.copy()
incidents["SLA Status"] = incidents.apply(calculate_sla, axis=1)

# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("Command Center")

view = st.sidebar.radio(
    "Select operational view",
    [
        "Executive Overview",
        "Incident Intelligence",
        "Batch & AutoSys SLAs",
        "Service Health",
        "Risk & Automation",
        "Management Dashboard",
        "Shift Handover",
        "SLA Breach Analytics"
    ]
)

st.sidebar.caption("Demo environment | Synthetic data")

# =====================================================
# EXECUTIVE OVERVIEW
# =====================================================

if view == "Executive Overview":

    st.header("Executive Overview")
    st.caption("Illustrative operational performance snapshot")

    current = st.session_state.incidents.copy()
    current["SLA Status"] = current.apply(calculate_sla, axis=1)

    active = current[current["Status"] != "Resolved"]

    open_count = len(active)
    breached_count = len(
        active[active["SLA Status"] == "Breached"]
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Service Availability", "99.92%", "+0.12%")
    c2.metric("Open Incidents", open_count)
    c3.metric("SLA Breaches", breached_count)
    c4.metric("Batch SLA Compliance", "83.3%", "+4.2%")

    st.subheader("Weekly Incident Volume")

    fig = px.bar(
        incidents_weekly,
        x="Day",
        y=["P1", "P2", "P3"],
        barmode="stack",
        color_discrete_sequence=[
            "#ef4444", "#f59e0b", "#38bdf8"
        ]
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1220",
        plot_bgcolor="#0b1220",
        legend_title="Severity"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Current Open Incidents")

    st.dataframe(
        active,
        use_container_width=True,
        hide_index=True
    )

# =====================================================
# INCIDENT INTELLIGENCE
# =====================================================

elif view == "Incident Intelligence":

    st.header("Incident Analysis & Resolution Guidance")
    st.caption(
        "Incident triage, ownership, SLA monitoring and resolution tracking"
    )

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

    st.subheader(
        f"{incident['Incident ID']} — {incident['Application']}"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Severity", incident["Severity"])
    c2.metric("Incident Age", f"{incident['Age (hrs)']} hrs")
    c3.metric("SLA", f"{incident['SLA (hrs)']} hrs")

    sla_status = calculate_sla(incident)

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

    # ---------------------------------------------
    # INCIDENT LIFECYCLE AND OWNERSHIP
    # ---------------------------------------------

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

    # ---------------------------------------------
    # SLA AND ESCALATION ENGINE
    # ---------------------------------------------

    st.subheader("SLA & Escalation Assessment")

    if sla_status == "Breached":
        st.error(
            "Escalation Level: HIGH — SLA breached. "
            "Notify the service manager and review recovery actions."
        )
    elif sla_status == "At Risk":
        st.warning(
            "Escalation Level: MEDIUM — SLA approaching breach. "
            "Review progress and confirm ownership."
        )
    elif sla_status == "Resolved":
        st.success("No active SLA escalation required.")
    else:
        st.info("Escalation Level: NORMAL — Continue monitoring.")

    if incident["Severity"] == "P1" and incident["Status"] != "Resolved":
        st.error(
            "P1 PRIORITY: Immediate technical review and "
            "stakeholder communication recommended."
        )

    # ---------------------------------------------
    # TROUBLESHOOTING GUIDANCE
    # ---------------------------------------------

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

    # ---------------------------------------------
    # NEW FEATURE 1: INCIDENT AUDIT TRAIL
    # ---------------------------------------------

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
        st.info(
            "No audit events recorded yet. "
            "Update an incident to generate its audit history."
        )

    # ---------------------------------------------
    # INCIDENT REGISTER
    # ---------------------------------------------

    st.subheader("Incident Register")

    updated = st.session_state.incidents.copy()
    updated["SLA Status"] = updated.apply(calculate_sla, axis=1)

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

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1220",
        plot_bgcolor="#0b1220"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("AI-Assisted Job Recommendations")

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

    st.markdown("""
    1. **Detect:** Centralize service, incident and batch alerts.
    2. **Analyze:** Identify recurring patterns and likely root causes.
    3. **Prioritize:** Use business impact and SLA risk.
    4. **Resolve:** Recommend actions and automate repeatable tasks.
    5. **Improve:** Track MTTR, SLA compliance and recurring incidents.
    """)

# =====================================================
# MANAGEMENT DASHBOARD
# =====================================================

elif view == "Management Dashboard":

    st.header("Management Command Dashboard")
    st.caption(
        "Operational ownership, team workload and SLA governance"
    )

    current = st.session_state.incidents.copy()
    current["SLA Status"] = current.apply(calculate_sla, axis=1)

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
        current["Status"]
        .value_counts()
        .reset_index()
    )
    status_data.columns = ["Status", "Count"]

    fig = px.pie(
        status_data,
        names="Status",
        values="Count",
        hole=0.45,
        color_discrete_sequence=[
            "#38bdf8", "#f59e0b", "#ef4444", "#22c55e"
        ]
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1220"
    )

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

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0b1220"
        )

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
                    "Incident ID",
                    "Application",
                    "Severity",
                    "Assigned Team",
                    "Owner",
                    "Status",
                    "SLA Status"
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
# NEW FEATURE 2: SHIFT HANDOVER
# =====================================================

elif view == "Shift Handover":

    st.header("Shift Handover Report")
    st.caption(
        "Structured operational handover for incoming support teams"
    )

    current = st.session_state.incidents.copy()
    current["SLA Status"] = current.apply(calculate_sla, axis=1)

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

        outgoing_lead = st.text_input(
            "Outgoing Shift Lead"
        )

        incoming_lead = st.text_input(
            "Incoming Shift Lead"
        )

        handover_notes = st.text_area(
            "General Handover Notes",
            placeholder="Enter pending activities, dependencies, risks and updates..."
        )

        handover_submitted = st.form_submit_button(
            "Generate Handover"
        )

    if handover_submitted:

        st.session_state["handover_details"] = {
            "Outgoing Shift": outgoing_shift,
            "Incoming Shift": incoming_shift,
            "Outgoing Lead": outgoing_lead,
            "Incoming Lead": incoming_lead,
            "Handover Notes": handover_notes,
            "Generated At": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }

    st.divider()
    st.subheader("Open Incident Handover Register")

    if not active.empty:

        handover_columns = [
            "Incident ID",
            "Application",
            "Severity",
            "Description",
            "Assigned Team",
            "Owner",
            "Status",
            "Age (hrs)",
            "SLA (hrs)",
            "SLA Status",
            "Resolution Notes"
        ]

        st.dataframe(
            active[handover_columns],
            use_container_width=True,
            hide_index=True
        )

        csv_data = active[handover_columns].to_csv(index=False)

        st.download_button(
            "Download Open Incident Handover CSV",
            data=csv_data.encode("utf-8"),
            file_name="shift_handover_incidents.csv",
            mime="text/csv"
        )

    else:
        st.success("No open incidents to hand over.")

    if "handover_details" in st.session_state:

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
# NEW FEATURE 3: SLA BREACH ANALYTICS
# =====================================================

elif view == "SLA Breach Analytics":

    st.header("SLA Breach Analytics")
    st.caption(
        "Analyze incident SLA performance across applications, "
        "severity levels and support teams"
    )

    current = st.session_state.incidents.copy()
    current["SLA Status"] = current.apply(calculate_sla, axis=1)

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
            active["SLA Status"]
            .value_counts()
            .reset_index()
        )

        sla_chart.columns = ["SLA Status", "Count"]

        fig = px.pie(
            sla_chart,
            names="SLA Status",
            values="Count",
            hole=0.45,
            color="SLA Status",
            color_discrete_map={
                "Breached": "#ef4444",
                "At Risk": "#f59e0b",
                "Within SLA": "#22c55e"
            }
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0b1220"
        )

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

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0b1220"
        )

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

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0b1220"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Detailed SLA Exception Register")

    exceptions = active[
        active["SLA Status"].isin(["Breached", "At Risk"])
    ]

    if not exceptions.empty:

        st.dataframe(
            exceptions[
                [
                    "Incident ID",
                    "Application",
                    "Severity",
                    "Assigned Team",
                    "Owner",
                    "Age (hrs)",
                    "SLA (hrs)",
                    "SLA Status"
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

st.caption(
    "Designed by Liril Sharma | IT Operations & Transformation "
    "Leadership | AIOps Portfolio Demonstration"
)
