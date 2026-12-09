is_raining = input("Enter if it is rainning, yes/no :")
if is_raining == "yes":
    is_windy = input("Enter if it windy, yes/no :")
    if is_windy == "yes":
        print("It is too windyy for an umbrella")
    else:
        print("Take an umbrella")
else:
    print("Enjoy your day")