# Encapsulation, Inheritance, and Polymorphism

class BankAccount:
    __balance = 0

    def __init__(self):
        print("welcome to your Account")


    def credit(self, amount):
        self.__balance = self.__balance + amount

    def debit(self, amount):
        self.__balance = self.__balance - amount

    def get_balance(self):
        return self.__balance


class NormalAccount(BankAccount):
    def __init__(self):
        super().__init__()


class StudentAccount(BankAccount):
    fee = 10

    def __init__(self):
        super().__init__()

    def debit(self, amount):
        super().debit(amount + self.fee)

