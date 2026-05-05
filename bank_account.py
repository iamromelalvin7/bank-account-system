"""This is representation of a typical Bank account in OOP"""
from datetime import date, datetime

import logging 

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

formatter = logging.Formatter('%(asctime)s:%(levelname)s:%(name)s:%(message)s')

# records all logs
all_handler = logging.FileHandler('bank_account.log')
all_handler.setLevel(logging.DEBUG)
all_handler.setFormatter(formatter)

# records only error logs
file_handler = logging.FileHandler('errors.log')
file_handler.setLevel(logging.ERROR)
file_handler.setFormatter(formatter)

stream_handler = logging.StreamHandler()
stream_handler.setFormatter(formatter)

if not logger.handlers: #this is to prevent the program from writing multiple logs when imported
    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)
    logger.addHandler(all_handler)
class BankAccount:
    def __init__(self, full_name, account_number, balance):
        self.__full_name = full_name
        self.__account_number = account_number
        self._balance = balance
        self.__transaction_history = []
        self.__datecreated = date.today()

        logger.info(f"New account created. Owner: {self.full_name} Account Number: {self.account_number} Date created: {self.datecreated}")

    def transaction_record(self, transaction_type, amount):
        _transaction_type = ("deposit", "withdrawal", "transfer-in", "transfer-out")
        if transaction_type.lower() in _transaction_type:
            new_transaction = { "type": transaction_type.title(),
                               "amount": amount,
                               "balance_after": self._balance,
                               "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M" )}
            self.__transaction_history.append(new_transaction)
            logger.debug(f"Transaction recorded: {transaction_type} of {amount} on {self.account_number}")
        
        else:
            logger.error(f"Unknown transaction type '{transaction_type}' on account {self.account_number}")

    def withdraw(self, amount):
        if not self._validate_amount(amount):
            return

        if self._balance < amount:
            logger.warning(f"Insufficient funds on account {self.account_number}. Attempted: {amount}, Available: {self.balance}")
            return
        
        self._balance -= amount

        self.transaction_record("Withdrawal", amount)
        logger.info(f"Withdrawal of {amount} successful. New balance: {self._balance}")
        

    def transfer(self, other, amount):
        if not isinstance(other, BankAccount):#this checks whether the account instance passed is an instance of the Bank Account class. So basically, it's checking whether or not the account exists
            logger.error(f"Transfer failed — invalid target account: {other}")
            return
        if not self._validate_amount(amount):
            return
        if self._balance < amount:
            logger.warning(f"Transfer failed on account {self.account_number}. Attempted: {amount}, Available: {self.balance}")
            return
        
        self._balance -= amount
        other._balance += amount

        self.transaction_record("Transfer-out", amount)
        other.transaction_record("Transfer-in", amount)

        logger.info(f"Transfer of {amount} from {self.account_number} to {other.account_number} successful!")
        return
    
        

    def deposit(self, amount):
        if not self._validate_amount(amount):
            return
        if amount <= 0:
            logger.warning(f"Invalid deposit amount: {amount}")
            return
        self._balance += amount
        self.transaction_record("Deposit", amount)
        logger.info(f"Deposit of {amount} successful. New balance: {self.balance}")

    def _validate_amount(self, amount):
        if not isinstance(amount, (int, float)):
            logger.error(f"Invalid amount type: {type(amount)} on account {self.account_number}")
            return False
        return True
    
    @property
    def full_name(self):
        return self.__full_name
    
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
        if not self._validate_amount(amount):
            return
        if (self._balance - amount) < CurrentAccount._overdraft_limit:
            logger.warning(f"Overdraft limit exceeded on account {self.account_number}")
            return
        
        self._balance -= amount
        self.transaction_record("Withdrawal", amount)

        if self._balance < 0:
            self.__overdraft = self._balance
            logger.warning(f"Account {self.account_number} is in overdraft. Current overdraft: {self.__overdraft}")
        else:
            logger.info(f"Withdrawal of {amount} successful on account {self.account_number}. New balance: {self._balance}")
class SavingsAccount(BankAccount):
    _interest_rate = 1.04
    _withdrawal_limit = 5

    def __init__(self, full_name, account_number, balance):
        super().__init__(full_name, account_number, balance)
        self.__withdrawal_count = 0


    def apply_interest(self):
        self._balance *= SavingsAccount._interest_rate
        logger.info(f"Interest applied on account {self.account_number}")

    def withdraw(self, amount):
        if not self._validate_amount(amount):
            return
        if self.__withdrawal_count >= SavingsAccount._withdrawal_limit:
            logger.warning(f"Withdrawal limit has been exceeded on {self.account_number}. Cannot perform transaction.")
        elif self._balance < amount:
            logger.warning(f"Insufficient funds on account {self.account_number}. Attempted: {amount}, Available: {self._balance}")
        else:
            self._balance -= amount
            self.transaction_record("Withdrawal", amount)
            self.__withdrawal_count += 1
            logger.info(f"Withdrawal of {amount} successful on account {self.account_number}. New balance: {self._balance}")

    def reset_withdrawal_count(self):
        self.__withdrawal_count = 0
        logger.info(f"Withdrawal count on {self.account_number} has been reset.")
    
    
        











