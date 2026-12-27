import streamlit as st

from components.layout import footer, header, sidebar
from components.styles import apply_styles
from services.state import init_session
from views import (
    batch, executive, handover, health,
    incidents, management, risk, sla_analytics
)

st.set_page_config(
    page_title="AIOps Command Center",
    page_icon="🖥️",
    layout="wide",
    initial_sidebar_state="expanded"
)

SCREENS = {
    "Executive Overview": executive,
    "Incident Intelligence": incidents,
    "Batch & AutoSys SLAs": batch,
    "Service Health": health,
    "Risk & Automation": risk,
    "Management Dashboard": management,
    "Shift Handover": handover,
    "SLA Breach Analytics": sla_analytics,
}

apply_styles()
header()
init_session()
view = sidebar(list(SCREENS))
SCREENS[view].render()
footer()
