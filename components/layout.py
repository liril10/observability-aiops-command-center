import streamlit as st


def header():
    st.markdown(
        '<div class="hero">'
        '<div class="hero-title">AIOps Command Center</div>'
        '<div class="hero-sub">See what is at risk, who owns it and what to do next. '
        'Open the menu (top left) to explore 8 modules.</div>'
        '<div class="hero-tag">Portfolio demo · Synthetic data · No live systems</div>'
        '</div>',
        unsafe_allow_html=True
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
