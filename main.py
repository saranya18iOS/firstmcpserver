from mcp.server.fastmcp import FastMCP

from services.leave_service import (
    get_leave_balance,
    apply_leave
)

mcp = FastMCP("LeaveManagementServer")


@mcp.tool()
def employee_leave_balance(emp_id: str):
    """
    Get leave balance and leave history of an employee.
    """
    return get_leave_balance(emp_id)


@mcp.tool()
def employee_apply_leave(
    emp_id: str,
    start_date: str,
    end_date: str,
    reason: str
):
    """
    Apply leave for an employee.
    """
    return apply_leave(
        emp_id,
        start_date,
        end_date,
        reason
    )




if __name__ == "__main__":
    mcp.run()   