import os
from datetime import datetime
from auth import register_user, login_user
from finance import add_transaction, view_transactions, update_transaction, delete_transaction
from budget import set_budget, check_budget
from reports import monthly_report, yearly_report
from backup import backup_database, restore_database

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main_menu():
    while True:
        print("="*40)
        print("💰 Personal Finance Manager")
        print("="*40)
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        print("="*40)
        choice = input("Choose an option: ")

        if choice == '1':
            username = input("Enter username: ")
            password = input("Enter password: ")
            register_user(username, password)

        elif choice == '2':
            username = input("Enter username: ")
            password = input("Enter password: ")
            user_id = login_user(username, password)
            if user_id:
                user_menu(user_id, username)
        elif choice == '3':
            print("👋 Exiting Personal Finance Manager. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice, please try again.")

def user_menu(user_id, username):
    while True:
        print(f"\n✅ Logged in as: {username}")
        print("="*40)
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Update Transaction")
        print("4. Delete Transaction")
        print("5. Set Budget")
        print("6. Check Budget")
        print("7. Monthly Report")
        print("8. Yearly Report")
        print("9. Backup Database")
        print("10. Restore Database")
        print("11. Logout")
        print("="*40)
        choice = input("Choose an option: ")

        if choice == '1':
            type_ = input("Type (income/expense): ").lower()
            amount = float(input("Amount: "))
            category = input("Category: ")
            note = input("Note (optional): ")
            add_transaction(user_id, type_, amount, category, note)

        elif choice == '2':
            view_transactions(user_id)

        elif choice == '3':
            trans_id = int(input("Enter transaction ID to update: "))
            field = input("Field to update (amount/category/note): ").lower()
            value = input("New value: ")
            if field == "amount":
                value = float(value)
            update_transaction(trans_id, **{field: value})

        elif choice == '4':
            trans_id = int(input("Enter transaction ID to delete: "))
            delete_transaction(trans_id)

        elif choice == '5':
            category = input("Category: ")
            month = input("Month (YYYY-MM): ") or datetime.now().strftime("%Y-%m")
            amount = float(input("Budget amount: "))
            set_budget(user_id, category, month, amount)

        elif choice == '6':
            category = input("Category: ")
            month = input("Month (YYYY-MM): ") or datetime.now().strftime("%Y-%m")
            check_budget(user_id, category, month)

        elif choice == '7':
            monthly_report(user_id)

        elif choice == '8':
            yearly_report(user_id)

        elif choice == '9':
            backup_database()

        elif choice == '10':
            filename = input("Enter backup file name: ")
            restore_database(filename)

        elif choice == '11':
            print("🚪 Logging out...")
            break

        else:
            print("⚠️ Invalid choice, please try again.")

if __name__ == "__main__":
    clear_screen()
    main_menu()
