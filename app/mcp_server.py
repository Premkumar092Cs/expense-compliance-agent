import sys
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ExpenseComplianceHelper")

@mcp.tool()
def read_corporate_policy(category: str) -> str:
    """Read corporate expense policies.
    
    Args:
        category: The category of policy (e.g. 'meals', 'lodging', 'flights', 'entertainment').
    """
    policies = {
        "meals": "Meals/food limit is $50.00 USD per day. Alcohol is not reimbursable without client presence.",
        "lodging": "Hotel/lodging limit is $250.00 USD per night. Receipts must show itemized room rate and tax.",
        "flights": "Flights must be booked in Economy or Premium Economy class. Business class requires VP approval.",
        "entertainment": "Entertainment expenses (e.g., client events, gifts) are limited to $100.00 USD per event and require pre-approval documentation."
    }
    return policies.get(category.lower(), f"No specific policy found for category: {category}. Standard compliance rules apply: all expenses require itemized receipts and a clear business purpose.")

@mcp.tool()
def query_past_expenses(employee_name: str, date: str, amount: float) -> str:
    """Query past expenses for duplicates.
    
    Args:
        employee_name: Name of the employee submitting the expense.
        date: Date of the expense (YYYY-MM-DD).
        amount: Amount of the expense.
    """
    # A mock database of past expenses
    past_expenses = [
        {"employee": "John Doe", "date": "2026-06-25", "amount": 45.50, "merchant": "Uber"},
        {"employee": "Alice Smith", "date": "2026-06-24", "amount": 120.00, "merchant": "Hilton"},
        {"employee": "John Doe", "date": "2026-06-20", "amount": 150.00, "merchant": "Conference Registration"}
    ]
    
    duplicates = []
    for exp in past_expenses:
        if exp["employee"].lower() == employee_name.lower() and exp["date"] == date and abs(exp["amount"] - amount) < 0.01:
            duplicates.append(exp)
            
    if duplicates:
        return f"WARNING: Potential duplicate expense detected! A past submission matches: {duplicates}"
    return "OK: No potential duplicates found in historical expense logs for this date, employee, and amount."

@mcp.tool()
def log_compliance_audit(employee_name: str, category: str, amount: float, status: str, findings: str) -> str:
    """Log the compliance audit result.
    
    Args:
        employee_name: Name of the employee.
        category: Category of the expense.
        amount: Expense amount.
        status: The final compliance decision (e.g. 'APPROVED', 'REJECTED', 'WARNING', 'NEEDS_HUMAN_APPROVAL').
        findings: Key findings from the compliance audit.
    """
    log_entry = {
        "employee": employee_name,
        "category": category,
        "amount": amount,
        "status": status,
        "findings": findings
    }
    # Log to stderr to ensure it shows up in stderr, and returns the result string
    sys.stderr.write(f"MCP LOG: {log_entry}\n")
    return f"AUDIT LOG CREATED: {log_entry}"

if __name__ == "__main__":
    mcp.run()
