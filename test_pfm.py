import unittest
from auth import register_user, login_user
from finance import add_transaction, view_transactions, delete_transaction, update_transaction
from budget import set_budget, check_budget
from reports import monthly_report, yearly_report
from datetime import datetime

class TestPersonalFinanceManager(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Runs once before all tests
        print("🧪 Database initialized for testing.")

    def test_1_register_and_login(self):
        # Test user registration and login
        self.assertTrue(register_user("testuser", "password123"))
        user_id = login_user("testuser", "password123")
        self.assertIsNotNone(user_id)

    def test_2_transactions(self):
        user_id = login_user("testuser", "password123")
        add_transaction(user_id, "income", 5000, "Salary")
        add_transaction(user_id, "expense", 1500, "Food")
        transactions = view_transactions(user_id)
        self.assertIsNotNone(transactions)

    def test_3_budget(self):
        user_id = login_user("testuser", "password123")
        month_str = datetime.now().strftime("%Y-%m")
        set_budget(user_id, "Food", month_str, 2000)
        remaining = check_budget(user_id, "Food", month_str)
        self.assertIsNotNone(remaining)

    def test_4_reports(self):
        user_id = login_user("testuser", "password123")
        income, expense, savings = monthly_report(user_id)
        self.assertGreaterEqual(income, 0)
        self.assertGreaterEqual(expense, 0)
        self.assertGreaterEqual(savings, -income)  # savings can be negative

if __name__ == "__main__":
    unittest.main()
