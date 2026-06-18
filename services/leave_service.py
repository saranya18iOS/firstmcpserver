from datetime import datetime
from data import employees


def get_leave_balance(emp_id: str):

    employee = employees.get(emp_id)

    if not employee:
        return {
            "status": "error",
            "message": "Employee not found"
        }

    return {
        "emp_id": emp_id,
        "name": employee["name"],
        "leave_balance": employee["leave_balance"],
        "leave_history": employee["leave_history"]
    }


def apply_leave(
    emp_id: str,
    start_date: str,
    end_date: str,
    reason: str
):

    employee = employees.get(emp_id)

    if not employee:
        return {
            "status": "error",
            "message": "Employee not found"
        }

    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")

    leave_days = (end - start).days + 1

    if leave_days <= 0:
        return {
            "status": "error",
            "message": "Invalid date range"
        }

    if leave_days > employee["leave_balance"]:
        return {
            "status": "failed",
            "message": "Insufficient leave balance"
        }

    employee["leave_balance"] -= leave_days

    employee["leave_history"].append(
        {
            "start_date": start_date,
            "end_date": end_date,
            "days": leave_days,
            "reason": reason
        }
    )

    return {
        "status": "success",
        "message": "Leave applied successfully",
        "remaining_balance": employee["leave_balance"]
    }