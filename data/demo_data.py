"""Synthetic demo data. Nothing here comes from a real system."""
import pandas as pd

INCIDENT_COLUMNS = ["Incident ID", "Application", "Severity", "Description",
                    "Age (hrs)", "SLA (hrs)", "Status", "Assigned Team",
                    "Owner", "Resolution Notes"]

L2, L3 = "L2 Application Support", "L3 Application Support"

INCIDENT_ROWS = [
    ["INC1001", "Payments", "P1", "Payment batch processing failure",
     2.5, 1.0, "In Progress", L2, "Rahul", ""],
    ["INC1002", "Customer Data", "P2", "Customer synchronization delay",
     1.2, 4.0, "Assigned", L2, "Amit", ""],
    ["INC1003", "Risk Engine", "P1", "Risk calculation job failure",
     3.0, 1.0, "New", L3, "Unassigned", ""],
    ["INC1004", "Reporting", "P3", "Delayed report generation",
     0.5, 8.0, "Resolved", L2, "Neha", "Report successfully regenerated."],
    ["INC1005", "Infrastructure", "P2", "Infrastructure performance degradation",
     2.0, 4.0, "In Progress", "Infrastructure", "Vikram", ""],
]

# Made-up weekly history. It is separate from the incident register above.
WEEKLY_HISTORY = pd.DataFrame({
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "P1": [2, 1, 3, 1, 2, 1, 0],
    "P2": [8, 6, 9, 7, 5, 4, 3],
    "P3": [15, 12, 18, 14, 13, 9, 8],
})

JOBS = pd.DataFrame({
    "Job": ["FIN_DAILY_LOAD", "CUSTOMER_SYNC", "RISK_CALC",
            "PAYMENT_BATCH", "REG_REPORT", "DATA_ARCHIVE"],
    "Application": ["Core Banking", "Customer Data", "Risk Engine",
                    "Payments", "Reporting", "Infrastructure"],
    "Status": ["Success", "Success", "Delayed", "Failed", "Success", "Running"],
    "Duration (min)": [24, 18, 52, 67, 31, 12],
    "SLA (min)": [30, 25, 40, 45, 40, 60],
})

SERVICES = pd.DataFrame({
    "Service": ["Payments", "Customer Data", "Risk Engine",
                "Reporting", "Core Banking", "Infrastructure"],
    "Availability (%)": [99.95, 99.82, 99.60, 99.91, 99.98, 99.90],
})


def initial_incidents():
    """Return a fresh copy of the starting incident register."""
    return pd.DataFrame(INCIDENT_ROWS, columns=INCIDENT_COLUMNS)
