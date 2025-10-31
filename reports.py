from database import get_db_connection
from datetime import datetime
from rich.console import Console
from rich.table import Table

console = Console()

def monthly_report(user_id, month, year):
    """Generate report for a specific month and year."""
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT type, SUM(amount) as total
        FROM transactions
        WHERE user_id=? AND strftime('%m', date)=? AND strftime('%Y', date)=?
        GROUP BY type
    """, (user_id, f"{int(month):02d}", str(year)))
    
    data = cur.fetchall()
    conn.close()

    total_income = 0
    total_expense = 0

    for row in data:
        if row["type"] == "income":
            total_income = row["total"]
        elif row["type"] == "expense":
            total_expense = row["total"]

    savings = total_income - total_expense

    # Display table
    table = Table(title=f"📆 Monthly Report: {month}/{year}")
    table.add_column("Category", style="cyan")
    table.add_column("Amount (₹)", justify="right", style="yellow")

    table.add_row("Total Income", f"{total_income:.2f}")
    table.add_row("Total Expense", f"{total_expense:.2f}")
    table.add_row("Savings", f"{savings:.2f}")

    console.print(table)


def yearly_report(user_id, year):
    """Generate report for a specific year."""
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT type, SUM(amount) as total
        FROM transactions
        WHERE user_id=? AND strftime('%Y', date)=?
        GROUP BY type
    """, (user_id, str(year)))
    
    data = cur.fetchall()
    conn.close()

    total_income = 0
    total_expense = 0

    for row in data:
        if row["type"] == "income":
            total_income = row["total"]
        elif row["type"] == "expense":
            total_expense = row["total"]

    savings = total_income - total_expense

    # Display
    table = Table(title=f"📅 Yearly Report: {year}")
    table.add_column("Category", style="cyan")
    table.add_column("Amount (₹)", justify="right", style="yellow")

    table.add_row("Total Income", f"{total_income:.2f}")
    table.add_row("Total Expense", f"{total_expense:.2f}")
    table.add_row("Savings", f"{savings:.2f}")

    console.print(table)
