from BankAccount import NormalAccount, StudentAccount

na = NormalAccount()
na.credit(500)
na.debit(100)

if na.get_balance() == 400:
    print("NormalAccount Test Passed")
else:
    print("NormalAccount Test Failed")

sa = StudentAccount()
sa.credit(500)
sa.debit(100)

if sa.get_balance() == 390:
    print("StudentAccount Test Passed")
else:
    print("StudentAccount Test Failed")
