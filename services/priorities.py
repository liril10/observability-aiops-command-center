"""Simple, fixed rules that rank open incidents. No AI involved."""

SEVERITY_ORDER = {"P1": 1, "P2": 2, "P3": 3}


def next_action(row):
    unassigned = str(row["Owner"]).strip().lower() in ("", "unassigned")
    breached = row["SLA Status"] == "Breached"
    if breached and unassigned:
        return "Assign an owner now and escalate"
    if breached:
        return "Escalate and agree a recovery time"
    if unassigned:
        return "Assign an owner"
    if row["SLA Status"] == "At Risk":
        return "Confirm progress before the SLA deadline"
    return "Monitor progress"


def top_priorities(incidents, limit=3):
    """Open incidents: severity first, then how much of the SLA is used."""
    data = incidents[incidents["Status"] != "Resolved"].copy()
    data["_rank"] = data["Severity"].map(SEVERITY_ORDER)
    data["_used"] = data["Age (hrs)"] / data["SLA (hrs)"]
    data = data.sort_values(["_rank", "_used"], ascending=[True, False]).head(limit)
    data["Next Action"] = [next_action(row) for _, row in data.iterrows()]
    return data.drop(columns=["_rank", "_used"])


def overall_status(incidents, jobs):
    """Red: a P1 has breached. Amber: any other SLA problem. Green: none."""
    active = incidents[incidents["Status"] != "Resolved"]
    breached = active["SLA Status"] == "Breached"
    if (breached & (active["Severity"] == "P1")).any():
        return "Red"
    if active["SLA Status"].isin(["Breached", "At Risk"]).any():
        return "Amber"
    if (jobs["SLA Result"] == "Breach").any():
        return "Amber"
    return "Green"
