# Bank Account System

A Python OOP implementation of a bank account system demonstrating class inheritance, encapsulation, and polymorphism.

---

## Overview

This project models a real-world banking system with three account types. Each account type inherits from a base `BankAccount` class and overrides withdrawal behaviour to enforce its own rules.

---

## Account Types

**BankAccount** — Base class. Handles deposits, withdrawals, transfers, and transaction history for a standard account.

**SavingsAccount** — Inherits from `BankAccount`. Limits withdrawals to 5 per month. Supports interest application at a fixed rate of 4%.

**CurrentAccount** — Inherits from `BankAccount`. Allows the balance to go negative up to an overdraft limit of -500.00.

---

## Features

- Deposit with input validation
- Withdrawal with insufficient funds protection
- Transfer between any two account instances
- Full transaction history stored as a list of dictionaries
- Overdraft support for current accounts
- Monthly withdrawal limit enforcement for savings accounts
- Interest application for savings accounts
- `__str__` representation for all accounts

---

## Project Structure

```
bank_account/
├── bank_account.py      # BankAccount, SavingsAccount, CurrentAccount classes
└── README.md
```

---

## Usage

```python
from bank_account import BankAccount, SavingsAccount, CurrentAccount

# Standard account
account = BankAccount("Romel Lartey", "ACC001", 1000)
account.deposit(500)
account.withdraw(200)
print(account.balance)        # 1300
print(account.history)        # List of transaction dictionaries

# Transfer between accounts
account2 = BankAccount("Kwame Mensah", "ACC002", 500)
account.transfer(account2, 300)
print(account.balance)        # 1000
print(account2.balance)       # 800

# Savings account
savings = SavingsAccount("Romel Lartey", "SAV001", 5000)
savings.withdraw(100)         # Allowed (1 of 5)
savings.apply_interest()      # Balance * 1.04
savings.reset_withdrawal_count()

# Current account with overdraft
current = CurrentAccount("Romel Lartey", "CUR001", 100)
current.withdraw(400)         # Allowed — balance goes to -300
current.withdraw(300)         # Blocked — would exceed -500 limit
```

---

## Transaction History Format

Every deposit, withdrawal, and transfer is recorded as a dictionary:

```python
{
    "type": "Withdrawal",
    "amount": 200,
    "balance_after": 800,
    "timestamp": "2026-05-03 14:32"
}
```

---

## Concepts Demonstrated

- Classes and instances
- Private and protected attributes
- Inheritance and `super()`
- Method overriding (polymorphism)
- `@property` decorators
- `__str__` dunder method
- Input validation
- Class variables vs instance variables

---

## Requirements

Python 3.x — no external dependencies.

---

## Author

Romel Lartey — University of Ghana, Computer Engineering