hours = int(input("Enter the hours spend for parking : "))
if hours == 0:
    print("Invalid Entry")
elif hours == 1 or hours == 2:
    print("20 Rs for parking")
elif hours >= 3 and hours <= 5:
    print("50 Rs for parking")
elif hours >=6 and hours <= 10:
    print("100 Rs for parking")
else:
    print("200 Rs for parking")