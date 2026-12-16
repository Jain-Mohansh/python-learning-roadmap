# create a InsufficientBalanceError and integrate with bank account

class InsufficientBalanceError(Exception):
    pass

balance = 5000

withdraw = int(input("Enter amount to withdraw: "))

if withdraw <= 0:
    print("Enter a positive amount.")
elif withdraw <= balance:
    balance -= withdraw
    print("Withdrawal successful!")
    print("Remaining balance:", balance)
else:
    raise InsufficientBalanceError(
        "Insufficient balance! Cannot withdraw this amount."
    )
