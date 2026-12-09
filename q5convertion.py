total_days = int(input("Enter the number of days : "))
years = total_days // 365
remaining_days = total_days % 365
months = remaining_days // 30
days = remaining_days % 30
print(f"{total_days} days is equal to: {years} year(s), {months} month(s), and {days} day(s).")
