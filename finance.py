from auth import get_db_connection
from rich.console import Console
from rich.table import Table

console = Console()

# -------------------------------
# Add a transaction
# -------------------------------
def add_transaction(user_id, t_type, category, amount, date):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO transactions (user_id, type, amount, category, date) VALUES (?, ?, ?, ?, ?)",
        (user_id, t_type, amount, category, date)
    )
    conn.commit()
    conn.close()
    console.print("[bold green]✅ Transaction added successfully![/bold green]")

# -------------------------------
# View all transactions
# -------------------------------
def view_transactions(user_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM transactions WHERE user_id=?", (user_id,))
    rows = cur.fetchall()
    conn.close()

    if not rows:
        console.print("[bold yellow]⚠️ No transactions found![/bold yellow]")
        return

    table = Table(title="📊 Transaction History", show_lines=True)
    table.add_column("ID", justify="center", style="cyan")
    table.add_column("Type", justify="center")
    table.add_column("Amount", justify="right")
    table.add_column("Category", justify="center")
    table.add_column("Date", justify="center")

    for row in rows:
        t_type = row["type"]
        # Color code: green for income, red for expense
        color = "green" if t_type == "income" else "red"
        type_display = f"[{color}]{t_type}[/{color}]"
        amount_display = f"[{color}]{row['amount']:.2f}[/{color}]"
        table.add_row(
            str(row["id"]),
            type_display,
            amount_display,
            row["category"] or "-",
            row["date"]
        )

    console.print(table)

# -------------------------------
# Delete a transaction
# -------------------------------
def delete_transaction(transaction_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM transactions WHERE id=?", (transaction_id,))
    conn.commit()
    conn.close()
    console.print(f"[bold red]❌ Transaction {transaction_id} deleted.[/bold red]")

# -------------------------------
# Update a transaction
# -------------------------------
def update_transaction(transaction_id, t_type=None, category=None, amount=None, date=None):
    conn = get_db_connection()
    cur = conn.cursor()

    # Fetch existing values
    cur.execute("SELECT * FROM transactions WHERE id=?", (transaction_id,))
    row = cur.fetchone()
    if not row:
        console.print(f"[bold red]❌ Transaction {transaction_id} not found.[/bold red]")
        return

    t_type = t_type or row["type"]
    category = category or row["category"]
    amount = amount or row["amount"]
    date = date or row["date"]

    cur.execute(
        "UPDATE transactions SET type=?, category=?, amount=?, date=? WHERE id=?",
        (t_type, category, amount, date, transaction_id)
    )
    conn.commit()
    conn.close()
    console.print(f"[bold green]✅ Transaction {transaction_id} updated successfully.[/bold green]")
