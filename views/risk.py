import pandas as pd
import streamlit as st




def render():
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
