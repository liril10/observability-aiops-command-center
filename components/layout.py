import streamlit as st


def header():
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


def sidebar(options):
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

    view = st.sidebar.radio(
        "NAVIGATION",
        options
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

    return view


def footer():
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
