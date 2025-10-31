import shutil
import os
import datetime
import sqlite3
import pandas as pd
from rich.console import Console

console = Console()

DB_NAME = "finance.db"
BACKUP_DIR = "backups"

os.makedirs(BACKUP_DIR, exist_ok=True)


def create_backup():
    """Creates a timestamped backup of the finance database."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = os.path.join(BACKUP_DIR, f"finance_backup_{timestamp}.db")

    try:
        shutil.copy2(DB_NAME, backup_file)
        console.print(f"[green]✅ Backup created successfully:[/] {backup_file}")
    except Exception as e:
        console.print(f"[red]⚠️ Error creating backup: {e}[/]")


def restore_backup(backup_file):
    """Restores a backup file as the current database."""
    if not os.path.exists(backup_file):
        console.print(f"[red]⚠️ Backup file not found![/]")
        return

    try:
        shutil.copy2(backup_file, DB_NAME)
        console.print(f"[green]✅ Database restored successfully from:[/] {backup_file}")
    except Exception as e:
        console.print(f"[red]⚠️ Error restoring backup: {e}[/]")


def export_to_csv():
    """Exports all user data to a CSV file for viewing in Excel."""
    try:
        conn = sqlite3.connect(DB_NAME)
        tables = ["users", "transactions", "budgets"]

        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        export_folder = f"exports_{timestamp}"
        os.makedirs(export_folder, exist_ok=True)

        for table in tables:
            df = pd.read_sql_query(f"SELECT * FROM {table}", conn)
            df.to_csv(f"{export_folder}/{table}.csv", index=False)

        conn.close()
        console.print(f"[cyan]📤 Export completed! Files saved in folder:[/] {export_folder}")
    except Exception as e:
        console.print(f"[red]⚠️ Error exporting data: {e}[/]")
