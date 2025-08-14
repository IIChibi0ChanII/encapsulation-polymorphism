class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        print("move")
class Car(Vehicle):
    pass
class Bike(Vehicle):
    def move(self):
        print("ride")
class Plane(Vehicle):
    def move(self):
        print("fly")

car_1 = Car("Tesla", "Cybertrunk")
bike_1 = Bike("Veloce", "Inferno")
plane_1 = Plane("Boeing", "777")

for x in (car_1, bike_1, plane_1):
    x.move()
    print(x.brand)
    print(x.model)

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print((f"Deposited: ${amount}"))
        else:
            print("invalid amount")
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"withdrew: ${amount}")
        else:
            print("insufficient balance")
    def get_balance(self):
        return self.__balance
account = BankAccount(1000000)
account.deposit(6000)
account.withdraw(750000)


print(account.__balance)