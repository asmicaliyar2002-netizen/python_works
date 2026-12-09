speed = int(input("Enter the speed : "))
if speed >= 0 and speed <= 60:
    print("Safe Driving")
elif speed >= 61 and speed <= 80:
    print("Warning")
elif speed >= 81 and speed <= 100:
    print("Fine 500")
elif speed >= 101 and speed <= 120:
    print("Fine 2000")
else:
    print("License Suspention Recommended")