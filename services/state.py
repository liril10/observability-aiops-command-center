import streamlit as st

from data.demo_data import JOBS, SERVICES, initial_incidents
from services.metrics import add_job_sla, add_sla_status, service_health


def init_session():
    if "incidents" not in st.session_state:
        st.session_state.incidents = initial_incidents()

    if "audit_log" not in st.session_state:
        st.session_state.audit_log = []

    if "handover_details" not in st.session_state:
        st.session_state.handover_details = None


def get_current_incidents():
    return add_sla_status(st.session_state.incidents)


def get_jobs():
    return add_job_sla(JOBS)


def get_services():
    return service_health(SERVICES, st.session_state.incidents)
