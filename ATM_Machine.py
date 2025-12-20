class BankAccount:
    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance

    def check_balance(self):
        print(f"Current Balance: {self.__balance}")
    
    def deposit(self,amount):
        if amount >= 0:
            self.__balance += amount
            print("Ammout Deposited Successfully")
        else:
            print("Invalid Amount")
    
    def withdraw_amount(self,amount):
        if amount >= 0:
            self.__balance -= amount
            print("Amount Withdrawn Successfully")

        else:
            print("Insufficient Balance")
name = input("Account Holder Name: ")
account = BankAccount(name , 100000)
 
while True:
    print("\n----- ATM MACHINE -----")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    try:
        choice = int(input("Choose Option (1-4): "))
    except ValueError:
        print("Enter Numbers Only")
        continue

    if choice == 1:
        account.check_balance()

    elif choice == 2:
        amount = int(input("Enter Deposit Amount: "))
        account.deposit(amount)

    elif choice == 3:
        amount = int(input("Enter Withdraw Amount: "))
        account.withdraw(amount)

    elif choice == 4:
        print("ATM Closed")
        break

    else:
        print("Invalid Choice")