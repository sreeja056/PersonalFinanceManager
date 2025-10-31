from rich.console import Console
from rich.table import Table
from database import get_db_connection

console = Console()

def show_dashboard(user_id):
    conn = get_db_connection()
    cur = conn.cursor()

    # Total income
    cur.execute("SELECT SUM(amount) FROM transactions WHERE user_id=? AND type='income'", (user_id,))
    total_income = cur.fetchone()[0] or 0

    # Total expenses
    cur.execute("SELECT SUM(amount) FROM transactions WHERE user_id=? AND type='expense'", (user_id,))
    total_expense = cur.fetchone()[0] or 0

    conn.close()

    savings = total_income - total_expense

    console.print("\n[bold cyan]📊 Monthly Financial Dashboard[/bold cyan]")
    console.print("========================================")
    console.print(f"Total Income  : [green]₹{total_income:.2f}[/green]")
    console.print(f"Total Expense : [red]₹{total_expense:.2f}[/red]")
    console.print(f"Savings       : [yellow]₹{savings:.2f}[/yellow]")
    console.print("========================================\n")
