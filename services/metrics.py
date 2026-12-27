"""Calculations shared by every screen. No Streamlit code here."""


def calculate_sla(row):
    if row["Status"] == "Resolved":
        return "Resolved"
    if row["Age (hrs)"] >= row["SLA (hrs)"]:
        return "Breached"
    if row["Age (hrs)"] >= row["SLA (hrs)"] * 0.75:
        return "At Risk"
    return "Within SLA"


def add_sla_status(incidents):
    data = incidents.copy()
    data["SLA Status"] = data.apply(calculate_sla, axis=1)
    return data


def add_job_sla(jobs):
    data = jobs.copy()
    late = data["Duration (min)"] > data["SLA (min)"]
    data["SLA Result"] = late.map({True: "Breach", False: "Within SLA"})
    return data


def job_compliance(jobs):
    """Percentage of jobs within SLA."""
    if len(jobs) == 0:
        return 100.0
    return (jobs["SLA Result"] != "Breach").mean() * 100


def average_availability(services):
    return services["Availability (%)"].mean()


def service_health(services, incidents):
    """Open P1 = Degraded, open P2 = Watch, otherwise Healthy."""
    open_items = incidents[incidents["Status"] != "Resolved"]

    def health(name):
        severities = set(open_items.loc[open_items["Application"] == name, "Severity"])
        if "P1" in severities:
            return "Degraded"
        if "P2" in severities:
            return "Watch"
        return "Healthy"

    data = services.copy()
    data["Health"] = data["Service"].map(health)
    return data
