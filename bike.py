bike_price = int(input("Enter the price : "))
if bike_price > 2000000:
    tax = bike_price * 0.12   #12/100 = 0.12
elif bike_price >= 1000000 and bike_price <= 2000000:
    tax = bike_price * 0.10
else:
    tax = bike_price * 0.07
print(f"Total price of the pike is {bike_price + tax}")