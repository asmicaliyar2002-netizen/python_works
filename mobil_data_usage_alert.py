data_used = int(input("Enter how many data used :"))
if data_used == 0:
    print("No Usage")
elif data_used == 1 or data_used == 2:
    print("Normal Usage")
elif data_used >= 3 and data_used <= 5:
    print("High Usage")
elif data_used >= 6 and data_used <= 8:
    print("Warning")
else:
    print("Limit Exceeded")