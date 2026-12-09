hours = int(input("Enter the no of hours : "))
minutes = float(input("Enter the minutes : "))
seconds = float(input("Enter the seconds : "))
total_number_of_seconds = (hours * 3600) + (minutes * 60) + seconds
print(f"Total seconds : {total_number_of_seconds}")