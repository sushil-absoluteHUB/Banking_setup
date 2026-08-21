"""
test_bank_accounts.py - Unit tests for BankAccount and SavingsAccount classes
"""

import unittest
from bank_account import BankAccount
from savings_account import SavingsAccount


class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.account = BankAccount("ACC-001", "Alice", 1000.0)

    def test_initialization(self):
        self.assertEqual(self.account.account_number, "ACC-001")
        self.assertEqual(self.account.account_holder, "Alice")
        self.assertEqual(self.account.balance, 1000.0)

    def test_negative_initial_balance_raises_error(self):
        with self.assertRaises(ValueError):
            BankAccount("ACC-002", "Bob", -100.0)

    def test_deposit_valid(self):
        result = self.account.deposit(500.0)
        self.assertTrue(result)
        self.assertEqual(self.account.balance, 1500.0)

    def test_deposit_invalid(self):
        result = self.account.deposit(-50.0)
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 1000.0)

    def test_withdraw_valid(self):
        result = self.account.withdraw(400.0)
        self.assertTrue(result)
        self.assertEqual(self.account.balance, 600.0)

    def test_withdraw_insufficient_funds(self):
        result = self.account.withdraw(1200.0)
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 1000.0)


class TestSavingsAccount(unittest.TestCase):
    def setUp(self):
        self.savings = SavingsAccount("SAV-001", "Charlie", 2000.0, interest_rate=0.05, minimum_balance=500.0)

    def test_inheritance(self):
        self.assertIsInstance(self.savings, BankAccount)

    def test_withdraw_respects_minimum_balance(self):
        # Balance is 2000. Attempting to withdraw 1600 leaves 400 (< 500 minimum balance) -> Should fail
        result = self.savings.withdraw(1600.0)
        self.assertFalse(result)
        self.assertEqual(self.savings.balance, 2000.0)

        # Withdrawing 1400 leaves 600 (>= 500 minimum balance) -> Should succeed
        result = self.savings.withdraw(1400.0)
        self.assertTrue(result)
        self.assertEqual(self.savings.balance, 600.0)

    def test_interest_calculation_and_apply(self):
        interest = self.savings.calculate_interest()
        self.assertEqual(interest, 100.0)  # 5% of 2000 = 100

        applied = self.savings.apply_interest()
        self.assertEqual(applied, 100.0)
        self.assertEqual(self.savings.balance, 2100.0)


if __name__ == "__main__":
    unittest.main()
