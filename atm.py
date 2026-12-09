balance = 5000
print("1) Check balance \n2) Deposit \n3) Withdraw amount \n4) Exit")
choice = input("Enter the choice :")
if choice == "1":
    print(f"your balance is {balance}")
elif choice == "2":
    deposit_amount = int(input("Enter the amount for deposit :"))
    balance += deposit_amount
    print(f"your balance after depositing {balance}")
elif choice == "3":
    withdraw_amount = int(input("Enter the amount you want to withdraw :"))
    if withdraw_amount > balance:
        print("insufficient amount")
    else:
        balance -= withdraw_amount
        print(f"your balance after the transaction{balance}")
elif choice == "4":
    print("thank you")
else:
    print("errorrr")