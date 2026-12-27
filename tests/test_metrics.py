from data.demo_data import JOBS, SERVICES, initial_incidents
from services.metrics import (add_job_sla, add_sla_status, average_availability,
                              calculate_sla, job_compliance, service_health)


def row(age, status="New"):
    return {"Status": status, "Age (hrs)": age, "SLA (hrs)": 4.0}


def test_sla_thresholds():
    assert calculate_sla(row(2.9)) == "Within SLA"
    assert calculate_sla(row(3.0)) == "At Risk"
    assert calculate_sla(row(4.0)) == "Breached"


def test_resolved_is_never_breached():
    assert calculate_sla(row(10, "Resolved")) == "Resolved"


def test_incident_breaches():
    data = add_sla_status(initial_incidents())
    assert (data["SLA Status"] == "Breached").sum() == 2


def test_job_compliance():
    assert round(job_compliance(add_job_sla(JOBS)), 1) == 66.7


def test_average_availability():
    assert round(average_availability(SERVICES), 2) == 99.86


def test_health_follows_incidents():
    incidents = initial_incidents()
    health = service_health(SERVICES, incidents).set_index("Service")["Health"]
    assert health["Payments"] == "Degraded"
    assert health["Customer Data"] == "Watch"
    incidents.loc[incidents["Application"] == "Payments", "Status"] = "Resolved"
    health = service_health(SERVICES, incidents).set_index("Service")["Health"]
    assert health["Payments"] == "Healthy"


def test_names_are_consistent():
    names = set(SERVICES["Service"])
    assert set(JOBS["Application"]) <= names
    assert set(initial_incidents()["Application"]) <= names
