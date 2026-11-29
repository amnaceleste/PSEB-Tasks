from BankAccount import BankAccount, NormalAccount, StudentAccount

ba = BankAccount()
ba.__balance = 9999
ba.credit(800)
ba.debit(300)
print(ba.get_balance())

na = NormalAccount()
na.credit(500)
na.debit(200)
print(na.get_balance())

sa = StudentAccount()
sa.credit(500)
sa.debit(200)
print(sa.get_balance())
