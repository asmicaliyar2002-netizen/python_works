balance = int(input("Enter the bank balance :"))
withdrawal_amount = int(input("Enter the amount to be withdraw :"))
if withdrawal_amount <= 0:
    print("Invalid Amount")
elif balance == 0:
    print("Account is Empty")
elif withdrawal_amount > balance:
    print("Insufficient balance")
elif withdrawal_amount == balance:
    print("Account will become empty")
else:
    print("transaction successful")
balance -= withdrawal_amount
print(f"available balance is {balance}")
