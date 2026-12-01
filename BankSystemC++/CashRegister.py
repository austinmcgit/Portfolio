"""
 A Class that represents a bank account.
 - The class must support the methods deposit, withdraw, and total_balance.
 - The currency has coins in these denominations: 1, 5, 10, 25, 100 (penny, nickel, dime, quarter, and dollar).
 - Total balance method:
     	* Returns the total balance in terms of cents.
- Deposit method:
        * Input format
        * Must allow multiple coins of multiple denominations to be deposited in one deposit.	
        * For example, you can deposit 3 dollars, 7 quarters, and 11 nickels in one call to deposit. That would increase the balance by 530 cents.
- Withdraw method:	
        * Input is the total amount to withdraw (in cents). 	
        * Return value is the coins that will make up the total withdraw, using the fewest number of coins required.	
        * Assume that the bank has an unlimited number of each denomination of coin available for withdrawals.
        * For example, if withdraw is passed the number 562, the return should be 5 dollars, 2 quarters, 1 dime, and 2 pennies.
"""
class BankAccount():
    currency = [100, 25, 10, 5, 1]
    balance = 0

    def __init__(self, balance):
        self.balance = balance

    def deposit(self, coins):
        # deposit coins to balance
        for coin, amount in coins.items():
            self.balance += coin*amount

    def withdraw(self, amount):
        # using fewest number of coins possible
        # 100, 25, 10, 5, 1
        # amount -= currency until amount == 0
        coins = {} # store denoms used in dict
        i = 0

        if amount > self.balance:
            return -1
        
        self.balance -= amount

        for cur in self.currency:
            if amount == 0:
                return coins
            units = amount//cur
            coins[cur] = units
            amount -= cur*units

        return coins

    def total_balance(self):
        return self.balance
    
class Tests():
    def constructor(self):
        bankAccount = BankAccount(balance = 15)
        return bankAccount

    def deposit(self, bankAccount, coins):
        bankAccount.deposit(coins)
        print(bankAccount.balance)

    def withdraw(self, bankAccount, amount):
        print(bankAccount.withdraw(amount))

    def total_balance(self, bankAccount):
        print(bankAccount.total_balance())

    def test(self):
        coins = {100:2, 25:1, 10:4, 5:10, 1:100}
        amount = 231
        bankAccount = self.constructor()
        self.deposit(bankAccount=bankAccount, coins=coins)
        self.withdraw(bankAccount=bankAccount, amount=amount)
        self.total_balance(bankAccount=bankAccount)


if __name__ == "__main__":
    tests = Tests()
    tests.test()

