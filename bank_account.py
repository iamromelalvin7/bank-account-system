"""This is representation of a typical Bank account in OOP"""
from datetime import date, datetime
from pprint import pprint

class BankAccount:
    def __init__(self, full_name, account_number, balance):
        self.__full_name = full_name
        self.__account_number = account_number
        self._balance = balance
        self.__transaction_history = []
        self.__datecreated = date.today()

    def transaction_record(self, transaction_type, amount):
        _transaction_type = ("deposit", "withdrawal", "transfer-in", "transfer-out")
        if transaction_type.lower() in _transaction_type:
            new_transaction = { "type": transaction_type.title(),
                               "amount": amount,
                               "balance_after": self._balance,
                               "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M" )}
            self.__transaction_history.append(new_transaction)
            
    def withdraw(self, amount):
        if self._balance < amount:
            print("Insufficient balance. Cannot complete transaction.")
            return
        
        self._balance -= amount

        self.transaction_record("Withdrawal", amount)
        

    def transfer(self, other, amount):
        if other:
            if self._balance < amount:
                print("Insufficient balance. Cannot complete transaction.")
                return
            
            self._balance -= amount
            other._balance += amount

            self.transaction_record("Transfer-out", amount)
            other.transaction_record("Transfer-in", amount)

            print(f"Transaction to {other.account_number} successful!")
            return
        print("Account does not exist.")
        return
        

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return
        self._balance += amount
        self.transaction_record("Deposit", amount)

    @property
    def balance(self):
        return self._balance
        

    @property
    def account_number(self):
        return self.__account_number

    @property
    def history(self):
        return self.__transaction_history
    
    @property
    def datecreated(self):
        return self.__datecreated
    
    def __str__(self):
        return f"{self.__full_name}: {self.__account_number}: {self._balance}"
    

class CurrentAccount(BankAccount):
    _overdraft_limit = -500.00
    def __init__(self, full_name, account_number, balance):
        super().__init__(full_name, account_number, balance)
        self.__overdraft = 0


    def withdraw(self, amount):
        if (self._balance - amount) < CurrentAccount._overdraft_limit:
            self.__overdraft = self._balance - amount
            print("Account balance exceeding overdraft limit. Transaction cannot be completed!")
            return
        
        self._balance -= amount
        self.transaction_record("Withdrawal", amount)

        if self._balance < 0:
            self.__overdraft = self._balance
            print(f"Warning: Account is in overdraft. Current overdraft: {self.__overdraft}")
            

class SavingsAccount(BankAccount):
    _interest_rate = 1.04
    _withdrawal_limit = 5

    def __init__(self, full_name, account_number, balance):
        super().__init__(full_name, account_number, balance)
        self.__withdrawal_count = 0


    def apply_interest(self):
        self._balance *= SavingsAccount._interest_rate

    def withdraw(self, amount):
        if self.__withdrawal_count >= SavingsAccount._withdrawal_limit:
            print("Withdrawal limit has been exceeded. Cannot perform transaction.")
        elif self._balance < amount:
            print("Insufficient balance. Cannot complete transaction.")
        else:
            self._balance -= amount
            self.transaction_record("Withdrawal", amount)
            self.__withdrawal_count += 1

    def reset_withdrawal_count(self):
        self.__withdrawal_count = 0
    
    
        



#Testing

acc1 = CurrentAccount("Romel Lartey", "12221111", 1000)
acc2 = CurrentAccount("Kim Lartey", "12221112", 500)
acc3 = ''
print(acc1.balance)
print(acc2.balance)

acc1.transfer(acc3, 500)

print(acc1.balance)
print(acc2.balance)

pprint(acc1.history)
print(acc2.datecreated)
    

            

