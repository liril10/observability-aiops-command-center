from datetime import datetime

import streamlit as st

from services.state import get_current_incidents


def render():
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
