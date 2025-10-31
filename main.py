from rich.console import Console
from rich.table import Table
from auth import register_user, login_user
from finance import add_transaction, view_transactions
from backup import create_backup, restore_backup, export_to_csv
from dashboard import show_dashboard
import getpass  # for password masking

console = Console()


def main():
    console.print("[bold cyan]\n💰 Welcome to Personal Finance Manager 💰[/bold cyan]")
    console.print("========================================\n")

    while True:
        console.print("[bold yellow]1.[/bold yellow] Register")
        console.print("[bold yellow]2.[/bold yellow] Login")
        console.print("[bold yellow]3.[/bold yellow] Exit")
        choice = input("\nEnter your choice: ")

        if choice == "1":
            username = input("Enter username: ")
            password = getpass.getpass("Enter password: ")  # masked input
            register_user(username, password)
            console.print("[bold green]✅ Registration successful![/bold green]\n")

        elif choice == "2":
            username = input("Enter username: ")
            password = getpass.getpass("Enter password: ")
            user_id = login_user(username, password)

            if user_id:
                console.print(f"[bold green]✅ Welcome back, {username}![/bold green]\n")
                show_dashboard(user_id)
                user_menu(user_id)
            else:
                console.print("[bold red]❌ Invalid credentials! Try again.[/bold red]\n")

        elif choice == "3":
            console.print("[bold cyan]👋 Thank you for using Personal Finance Manager![/bold cyan]")
            break

        else:
            console.print("[bold red]❌ Invalid choice! Please try again.[/bold red]\n")


def user_menu(user_id):
    while True:
        console.print("\n[bold cyan]--- Personal Finance Menu ---[/bold cyan]")
        console.print("[bold yellow]1.[/bold yellow] Add Transaction")
        console.print("[bold yellow]2.[/bold yellow] View Transactions")
        console.print("[bold yellow]3.[/bold yellow] Create Backup")
        console.print("[bold yellow]4.[/bold yellow] Restore Backup")
        console.print("[bold yellow]5.[/bold yellow] Export to CSV")
        console.print("[bold yellow]6.[/bold yellow] Logout")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            t_type = input("Enter type (income/expense): ").lower()
            category = input("Enter category (e.g., food, salary): ")
            amount = float(input("Enter amount: "))
            date = input("Enter date (YYYY-MM-DD): ")

            add_transaction(user_id, t_type, category, amount, date)
            console.print("[bold green]✅ Transaction added successfully![/bold green]")

        elif choice == "2":
            view_transactions(user_id)  # should display color-coded table

        elif choice == "3":
            console.print("[cyan]📦 Creating backup...[/cyan]")
            create_backup()
            console.print("[bold green]✅ Backup completed successfully![/bold green]")

        elif choice == "4":
            console.print("[yellow]🔄 Restoring backup...[/yellow]")
            restore_backup()
            console.print("[bold green]✅ Restore complete![/bold green]")

        elif choice == "5":
            export_to_csv(user_id)
            console.print("[bold cyan]📁 Data exported to CSV successfully![/bold cyan]")

        elif choice == "6":
            console.print("[bold cyan]👋 Logged out successfully![/bold cyan]\n")
            break

        else:
            console.print("[bold red]❌ Invalid choice! Please try again.[/bold red]\n")


if __name__ == "__main__":
    main()
