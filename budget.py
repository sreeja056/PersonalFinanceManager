from database import get_db_connection
from rich.console import Console
from rich.table import Table

console = Console()

def set_budget(user_id, category, month, year, amount):
    """Set or update a monthly budget for a specific category."""
    conn = get_db_connection()
    cur = conn.cursor()

    month_str = f"{int(month):02d}"
    month_id = f"{month_str}-{year}"

    try:
        cur.execute("""
            INSERT OR REPLACE INTO budgets (user_id, category, month, amount)
            VALUES (?, ?, ?, ?)
        """, (user_id, category, month_id, amount))
        conn.commit()
        console.print(f"[green]✅ Budget set for {category} ({month}/{year}): ₹{amount}[/]")
    except Exception as e:
        console.print(f"[red]⚠️ Error setting budget: {e}[/]")
    finally:
        conn.close()


def check_budget(user_id, category, month, year):
    """Check how much of the budget is spent."""
    conn = get_db_connection()
    cur = conn.cursor()

    month_str = f"{int(month):02d}"
    month_id = f"{month_str}-{year}"

    # Get the budget
    cur.execute("""
        SELECT amount FROM budgets
        WHERE user_id=? AND category=? AND month=?
    """, (user_id, category, month_id))
    budget = cur.fetchone()

    # Get total expenses for that category & month
    cur.execute("""
        SELECT SUM(amount) FROM transactions
        WHERE user_id=? AND category=? 
        AND type='expense' 
        AND strftime('%m', date)=? 
        AND strftime('%Y', date)=?
    """, (user_id, category, month_str, str(year)))
    total_spent = cur.fetchone()[0] or 0
    conn.close()

    if budget:
        budget_amount = budget["amount"]
        remaining = budget_amount - total_spent

        if remaining < 0:
            console.print(f"[bold red]🚨 Budget exceeded for {category}! Spent ₹{abs(remaining)} over limit.[/]")
        else:
            console.print(f"[yellow]✅ Remaining budget for {category}: ₹{remaining:.2f}[/]")
    else:
        console.print(f"[blue]ℹ️ No budget set for {category} in {month}/{year}[/]")


def view_budgets(user_id, month, year):
    """Show all budgets for a given month."""
    conn = get_db_connection()
    cur = conn.cursor()

    month_str = f"{int(month):02d}"
    month_id = f"{month_str}-{year}"

    cur.execute("""
        SELECT category, amount FROM budgets
        WHERE user_id=? AND month=?
    """, (user_id, month_id))
    rows = cur.fetchall()
    conn.close()

    if not rows:
        console.print(f"[blue]ℹ️ No budgets set for {month}/{year}[/]")
        return

    table = Table(title=f"📊 Budgets for {month}/{year}")
    table.add_column("Category", style="magenta")
    table.add_column("Budget (₹)", justify="right", style="yellow")

    for row in rows:
        table.add_row(row["category"], f"{row['amount']:.2f}")

    console.print(table)
