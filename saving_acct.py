"""
savings_account.py - Child Class (Derived Class) for Savings Bank Account
"""

from bank_account import BankAccount


class SavingsAccount(BankAccount):
    """
    Child class representing a Savings Account, inheriting from BankAccount.
    Adds features such as interest calculation/accrual and minimum balance restrictions.
    """

    def __init__(
        self,
        account_number: str,
        account_holder: str,
        initial_balance: float = 0.0,
        interest_rate: float = 0.04,
        minimum_balance: float = 500.0,
    ) -> None:
        """
        Initialize a new SavingsAccount instance.

        :param account_number: Unique identifier for the account
        :param account_holder: Name of the account owner
        :param initial_balance: Initial balance (default: 0.0)
        :param interest_rate: Annual interest rate as a decimal (e.g., 0.04 for 4%)
        :param minimum_balance: Minimum required balance for the savings account (default: 500.0)
        """
        # Call parent class initializer
        super().__init__(account_number, account_holder, initial_balance)

        if interest_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        if minimum_balance < 0:
            raise ValueError("Minimum balance cannot be negative.")

        self._interest_rate: float = float(interest_rate)
        self._minimum_balance: float = float(minimum_balance)

    @property
    def interest_rate(self) -> float:
        """Get the interest rate as a decimal."""
        return self._interest_rate

    @interest_rate.setter
    def interest_rate(self, rate: float) -> None:
        """Set a new interest rate."""
        if rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        self._interest_rate = float(rate)

    @property
    def minimum_balance(self) -> float:
        """Get the minimum required balance."""
        return self._minimum_balance

    def withdraw(self, amount: float) -> bool:
        """
        Withdraw a specified amount from the savings account.
        Overrides parent withdraw to enforce minimum balance rule.

        :param amount: Amount to withdraw
        :return: True if withdrawal succeeds, False otherwise
        """
        if amount <= 0:
            print(f"[{self._account_number}] Withdrawal Error: Amount must be greater than $0.00.")
            return False

        # Check if withdrawal would breach minimum balance requirement
        if (self._balance - amount) < self._minimum_balance:
            print(
                f"[{self._account_number}] Withdrawal Error: Cannot withdraw ${amount:,.2f}. "
                f"Minimum balance of ${self._minimum_balance:,.2f} must be maintained. "
                f"Available to withdraw: ${max(0.0, self._balance - self._minimum_balance):,.2f}"
            )
            return False

        # Delegate actual balance reduction to parent class implementation logic
        return super().withdraw(amount)

    def calculate_interest(self) -> float:
        """
        Calculate interest accrued based on current balance and interest rate.

        :return: Accrued interest amount
        """
        return self._balance * self._interest_rate

    def apply_interest(self) -> float:
        """
        Calculate and add accrued interest into the account balance.

        :return: Interest amount added to the balance
        """
        interest_earned = self.calculate_interest()
        if interest_earned > 0:
            self._balance += interest_earned
            print(
                f"[{self._account_number}] Interest Applied ({self._interest_rate * 100:.2f}%): "
                f"+${interest_earned:,.2f}. New Balance: ${self._balance:,.2f}"
            )
        else:
            print(f"[{self._account_number}] No interest applied (Balance is $0.00).")
        return interest_earned

    def display_info(self) -> str:
        """
        Return formatted string containing savings account details, extending parent info.
        """
        base_info = super().display_info()
        return (
            base_info.replace("Account Type   : Standard Bank Account", "Account Type   : Savings Bank Account")
            + f"\nInterest Rate  : {self._interest_rate * 100:.2f}% p.a."
            + f"\nMinimum Balance: ${self._minimum_balance:,.2f}"
        )

    def __str__(self) -> str:
        return (
            f"SavingsAccount(Holder: {self._account_holder}, AccNo: {self._account_number}, "
            f"Balance: ${self._balance:,.2f}, Interest: {self._interest_rate * 100:.1f}%, MinBal: ${self._minimum_balance:,.2f})"
        )

    def __repr__(self) -> str:
        return (
            f"SavingsAccount('{self._account_number}', '{self._account_holder}', "
            f"{self._balance}, {self._interest_rate}, {self._minimum_balance})"
        )
