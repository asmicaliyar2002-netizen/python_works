# ask the total price of the bill,then ask how many dinners there are.
# divide the total bill by the number of dinners and show how much each 
# person must pay

price = float(input("Enter the total price of the bill : "))
numbers = int(input("Enter the dinner persons : "))
split = price / numbers
print("Each person should pay=",split)