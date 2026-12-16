from datetime import datetime

class Account:
    def __init__(self, last_name, account_number, interest_rate, open_date, balance):
        self.last_name = last_name
        self.account_number = account_number
        self.interest_rate = interest_rate
        self.open_date = open_date
        self.balance = balance

    def change_owner(self, new_last_name):
        self.last_name = new_last_name
        print(f"Владелец счета изменен на: {self.last_name}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Недостаточно средств!")
        else:
            self.balance -= amount
            print(f"Снято {amount} руб. Остаток: {self.balance} руб.")

    def deposit(self, amount):
        self.balance += amount
        print(f"Счет пополнен на {amount} руб. Текущий баланс: {self.balance} руб.")

    def calculate_interest(self):
        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest
        print(f"Начислены проценты: {interest} руб. Новый баланс: {self.balance} руб.")

    def convert_to_usd(self, exchange_rate):
        usd_amount = self.balance / exchange_rate
        print(f"Баланс в долларах (курс {exchange_rate}): {usd_amount:.2f} $")

    def __str__(self):
        return f"Счет {self.account_number} | Владелец: {self.last_name} | Баланс: {self.balance} руб."

acc = Account("Коломыцев", "1234567890", 5.0, "2023-01-15", 10000.0)
print(acc)
acc.deposit(5000)
acc.withdraw(2000)
acc.calculate_interest()
acc.change_owner("Браславский")
acc.convert_to_usd(90.5)