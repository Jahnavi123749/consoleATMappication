import time

class Validation:
    accountNumber = 54321
    password = 9876

    def validate(self, a, b):
        print("pls wait..")
        
        time.sleep(4)

        if Validation.accountNumber == a and Validation.password == b:
            print("Validation Successful!!")
            return True
        else:
            print("Account number or password is incorrect. Try after some time!")
            exit()


class AccountOperations:
    balance = 0
    statement = []

    def deposit(self, amount):
        print("pls wait..")
        time.sleep(2)

        self.balance += amount
        self.statement.append(f"Deposit: {amount}")
        print("Amount deposited successfully!!")
        print(f"Balance: {self.balance}")

    def withdraw(self, amount):
        print("pls wait..")
        time.sleep(2)

        if amount <= self.balance and amount > 0:
            self.balance -= amount
            self.statement.append(f"Withdraw: {amount}")
            print("Collect your amount!!")
            print(f"Balance: {self.balance}")
        else:
            print("Insufficient balance. Withdrawal not possible!")

    def changepin(self, oldpin, newpin):
        print("changing pin.. pls wait..")
        time.sleep(2)

        if oldpin == Validation.password:
            Validation.password = newpin
            print("Pin changed successfully!!")
        else:
            print("Invalid password. Try again!!")

    def ministatement(self):
        print("Generating Mini Statement.. pls wait..")
        time.sleep(2)

        for i in self.statement:
            print(i)

        print(f"Account Balance: {self.balance}")

    def exitApp(self):
        print("Thank you, visit again!!")
        exit()


print("Welcome to ICICI Bank!!")

a = int(input("Enter Account Number: "))
b = int(input("Enter 4-digit ATM pin: "))

v = Validation()
if v.validate(a, b):
    aop = AccountOperations()

    while True:
        print("\nChoose from the following options:")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Change pin")
        print("4. Mini Statement")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            amount = int(input("Enter amount to be deposited: "))
            if amount > 0 and amount % 100 == 0:
                aop.deposit(amount)
            else:
                print("Please enter valid amount in multiples of hundreds")

        elif choice == 2:
            amount = int(input("Enter amount to be withdrawn: "))
            if amount > 0 and amount % 100 == 0:
                aop.withdraw(amount)
            else:
                print("Please enter valid amount in multiples of hundreds")

        elif choice == 3:
            oldpin = int(input("Enter old pin: "))
            newpin = int(input("Enter new pin: "))
            confirmpin = int(input("Confirm pin: "))

            if newpin == confirmpin:
                aop.changepin(oldpin, newpin)
            else:
                print("New pin and confirm pin do not match")

        elif choice == 4:
            aop.ministatement()

        elif choice == 5:
            aop.exitApp()

        else:
            print("Invalid choice!! Try again")