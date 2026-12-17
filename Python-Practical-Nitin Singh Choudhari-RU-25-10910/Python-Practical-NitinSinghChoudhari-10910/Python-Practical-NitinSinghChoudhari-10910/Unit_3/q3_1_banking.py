# Name: Nitin Singh Choudhari
# Roll Number: RU-25-10910
# Unit: 3
# Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, number, holder, balance=0):
        self._account_number = number
        self.holder = holder
        self.__balance = balance
        self.history = [f"Opened with {balance}"]
        BankAccount.total_accounts += 1

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        self.__balance += amount
        self.history.append(f"Deposit {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient balance (overdraft not allowed).")
        self.__balance -= amount
        self.history.append(f"Withdraw {amount}")

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def is_valid_number(number):
        return number.isdigit() and len(number) == 6


accounts = {}


def find(prompt="Account number: "):
    number = input(prompt).strip()
    if number not in accounts:
        raise ValueError("Account not found.")
    return accounts[number]


while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Details 6.Set rate 7.Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "1":
            number = input("6-digit account number: ").strip()
            if not BankAccount.is_valid_number(number) or number in accounts:
                print("Invalid or duplicate account number.")
                continue
            name = input("Holder name: ")
            amount = float(input("Opening balance: "))
            if amount < 0:
                raise ValueError("Balance cannot be negative.")
            accounts[number] = BankAccount(number, name, amount)
            print("Created. Total accounts:", BankAccount.total_accounts)
        elif choice == "2":
            find().deposit(float(input("Amount: ")))
            print("Deposited.")
        elif choice == "3":
            find().withdraw(float(input("Amount: ")))
            print("Withdrawn.")
        elif choice == "4":
            source = find("From account: ")
            target = find("To account: ")
            source.transfer(target, float(input("Amount: ")))
            print("Transferred.")
        elif choice == "5":
            acc = find()
            print(f"{acc.holder} | Balance: {acc.balance:.2f} | Rate: {acc.interest_rate}%")
            print("\n".join(acc.history))
        elif choice == "6":
            BankAccount.set_interest_rate(float(input("New rate: ")))
            print("Rate updated.")
        elif choice == "7":
            break
        else:
            print("Invalid choice.")
    except ValueError as e:
        print("Error:", e)
