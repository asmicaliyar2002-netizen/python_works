# find simple intrest

principle_amnt = float(input("Enter the principle amount : "))
rate = float(input("Enter the rate of interest : "))
tenure = float(input("Enter the number of year : "))

simple_intrest = (principle_amnt * rate * tenure) / 100
print(f"simple interest of the amount is {simple_intrest}")