from data.demo_data import JOBS, initial_incidents
from services.metrics import add_job_sla, add_sla_status
from services.priorities import overall_status, top_priorities


def current():
    return add_sla_status(initial_incidents())


def test_most_overdue_p1_is_first():
    assert list(top_priorities(current())["Incident ID"]) == ["INC1003", "INC1001", "INC1005"]


def test_unassigned_breach_action():
    first = top_priorities(current()).iloc[0]
    assert first["Next Action"] == "Assign an owner now and escalate"


def test_status_is_red_with_breached_p1():
    assert overall_status(current(), add_job_sla(JOBS)) == "Red"


def test_status_is_green_when_all_clear():
    incidents = current()
    incidents["Status"] = "Resolved"
    jobs = add_job_sla(JOBS)
    jobs["SLA Result"] = "Within SLA"
    assert overall_status(incidents, jobs) == "Green"
