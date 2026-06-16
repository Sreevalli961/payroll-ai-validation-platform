def run(data):

    issues = []

    if data["timesheet_hours"] > data["paid_hours"]:
        issues.append("underpayment_detected")

    return {
        "issues": issues
    }