import streamlit as st


def header():
    st.markdown(
        '<div class="hero">'
        '<div class="hero-title">AIOps Command Center</div>'
        '<div class="hero-sub">See what is at risk, who owns it and what to do next. '
        'Pick a module below to explore.</div>'
        '<div class="hero-tag">Portfolio demo · Synthetic data · No live systems</div>'
        '</div>',
        unsafe_allow_html=True
    )


def sidebar(options):
    view = st.selectbox("📂 Choose a module (8 available)", options)

    st.sidebar.markdown("### AIOps Center")
    st.sidebar.caption("Portfolio demo · Synthetic data only")
    st.sidebar.caption("Designed by Liril Sharma | IT Operations & Transformation")

    return view


def footer():
    st.divider()
    st.markdown(
        '<div style="text-align:center;padding:18px;color:#829ab8;font-size:12px;">'
        'Designed by Liril Sharma | IT Operations & Transformation Leadership<br>'
        'AIOps Portfolio Demonstration | Synthetic Data Environment</div>',
        unsafe_allow_html=True
    )