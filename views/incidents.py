from datetime import datetime

import pandas as pd
import streamlit as st

from services.metrics import calculate_sla
from services.state import get_current_incidents, get_jobs


def render():
    jobs = get_jobs()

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
