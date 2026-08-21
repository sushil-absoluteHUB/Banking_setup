"""
main.py - Demonstration script for BankAccount parent class and SavingsAccount child class
"""

from bank_account import BankAccount
from savings_account import SavingsAccount


def main():
    print("=" * 60)
    print("      BANK ACCOUNT SYSTEM DEMONSTRATION (OOP CONCEPT)")
    print("=" * 60)

    # 1. Demonstrating Parent Class: BankAccount
    print("\n--- 1. Creating Base BankAccount (Parent Class) ---")
    base_acc = BankAccount(account_number="ACC-1001", account_holder="John Doe", initial_balance=1000.0)
    print(base_acc.display_info())
    print("\n[Performing standard operations on Parent Class]")
    base_acc.deposit(500.0)
    base_acc.withdraw(300.0)
    base_acc.withdraw(2000.0)  # Should fail due to insufficient balance

    # 2. Demonstrating Child Class: SavingsAccount
    print("\n" + "-" * 60)
    print("--- 2. Creating SavingsAccount (Child Class - Inherits from BankAccount) ---")
    savings_acc = SavingsAccount(
        account_number="SAV-5002",
        account_holder="Jane Smith",
        initial_balance=2500.0,
        interest_rate=0.05,        # 5% annual interest
        minimum_balance=500.0       # $500 minimum balance required
    )
    print(savings_acc.display_info())

    # 3. Demonstrating Method Overriding & Minimum Balance Enforcement
    print("\n--- 3. Testing Minimum Balance Rule (Child Class Feature) ---")
    savings_acc.deposit(500.0)     # Balance becomes $3,000.00
    print("\nAttempting to withdraw $2,200.00 (Leaves $800.00 - Allowed):")
    savings_acc.withdraw(2200.0)   # Balance becomes $800.00

    print("\nAttempting to withdraw $400.00 (Leaves $400.00 < Min Balance $500 - Denied):")
    savings_acc.withdraw(400.0)    # Denied because remaining balance would be below $500.00

    # 4. Demonstrating Specialized Methods (Interest Calculation)
    print("\n--- 4. Testing Interest Calculation & Accrual ---")
    current_interest = savings_acc.calculate_interest()
    print(f"Calculated 5.0% Interest on ${savings_acc.balance:,.2f}: ${current_interest:,.2f}")
    savings_acc.apply_interest()   # Adds interest to balance

    # 5. Polymorphism Demonstration
    print("\n" + "-" * 60)
    print("--- 5. Polymorphism & Class Summary ---")
    accounts = [base_acc, savings_acc]

    for acc in accounts:
        print("\n" + str(acc))
        print(f"Is instance of BankAccount? {isinstance(acc, BankAccount)}")
        print(f"Is instance of SavingsAccount? {isinstance(acc, SavingsAccount)}")


if __name__ == "__main__":
    main()
