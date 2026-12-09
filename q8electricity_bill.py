power = float(input("Enter the power in watts : "))
time = float(input("Enter the time in hours : "))
energy = (power * time) / 1000
cost_per_unit =  float(input("Enter the cost per unit : "))

total_cost = energy * cost_per_unit
print(f"The total cost of the electricity bill is {total_cost}")