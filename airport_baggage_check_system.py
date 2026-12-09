weight = float(input("Enter the weight of the baggage :"))
if weight == 0:
    print("No Luggage")
elif weight >= 1 and weight <= 15:
    print("Allowed")
elif weight >= 16 and weight <= 25:
    print("Extra charge")
elif weight >= 26 and weight <= 40:
    print("Heavy Baggage")
else:
    print("Not Allowed")