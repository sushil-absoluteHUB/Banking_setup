"""
bank_account.py - Parent Class (Base Class) for Bank Account System
"""


class BankAccount:
    """
    Parent class representing a general Bank Account.
    Provides fundamental banking operations such as deposit, withdrawal, and balance inquiry.
    """

    def __init__(self, account_number: str, account_holder: str, initial_balance: float = 0.0) -> None:
        """
        Initialize a new BankAccount instance.

        :param account_number: Unique identifier for the account
        :param account_holder: Name of the account owner
        :param initial_balance: Initial opening balance (default: 0.0)
        """
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self._account_number: str = account_number
        self._account_holder: str = account_holder
        self._balance: float = float(initial_balance)

    @property
    def account_number(self) -> str:
        """Get the account number."""
        return self._account_number

    @property
    def account_holder(self) -> str:
        """Get the account holder name."""
        return self._account_holder

    @property
    def balance(self) -> float:
        """Get the current account balance."""
        return self._balance

    def deposit(self, amount: float) -> bool:
        """
        Deposit a specified amount into the account.

        :param amount: Amount to deposit (must be positive)
        :return: True if deposit succeeds, False otherwise
        """
        if amount <= 0:
            print(f"[{self._account_number}] Deposit Error: Amount must be greater than $0.00.")
            return False

        self._balance += amount
        print(f"[{self._account_number}] Deposited ${amount:,.2f}. New Balance: ${self._balance:,.2f}")
        return True

    def withdraw(self, amount: float) -> bool:
        """
        Withdraw a specified amount from the account.

        :param amount: Amount to withdraw (must be positive and <= current balance)
        :return: True if withdrawal succeeds, False otherwise
        """
        if amount <= 0:
            print(f"[{self._account_number}] Withdrawal Error: Amount must be greater than $0.00.")
            return False

        if amount > self._balance:
            print(
                f"[{self._account_number}] Withdrawal Error: Insufficient funds. "
                f"Balance: ${self._balance:,.2f}, Requested: ${amount:,.2f}"
            )
            return False

        self._balance -= amount
        print(f"[{self._account_number}] Withdrew ${amount:,.2f}. Remaining Balance: ${self._balance:,.2f}")
        return True

    def display_info(self) -> str:
        """Return formatted string containing account details."""
        return (
            f"Account Type   : Standard Bank Account\n"
            f"Account Number : {self._account_number}\n"
            f"Account Holder : {self._account_holder}\n"
            f"Current Balance: ${self._balance:,.2f}"
        )

    def __str__(self) -> str:
        return f"BankAccount(Holder: {self._account_holder}, AccNo: {self._account_number}, Balance: ${self._balance:,.2f})"

    def __repr__(self) -> str:
        return f"BankAccount('{self._account_number}', '{self._account_holder}', {self._balance})"
