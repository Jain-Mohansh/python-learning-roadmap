# create a InsufficientBalanceError and integrate with bank account

class InsufficientBalanceError(Exception):
    pass

balance = 5000

withdraw = int(input("Enter amount to withdraw: "))

if withdraw <= balance:
    balance -= withdraw
    print("Withdrawal successful!")
    print("Remaining balance:", balance)
else:
    raise InsufficientBalanceError(
        "Insufficient balance! Cannot withdraw this amount."
    )