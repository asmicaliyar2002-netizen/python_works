priority = int(input("Enter the priority value range from 0 to 10 : "))
if priority >= 0 and priority <=10:
    if priority == 0:
        print("No treatment required")
    elif priority >= 1 and priority <= 3:
        print("Normal Checkup")
    elif priority >= 4 and priority <= 6:
        print("Priority consultation")
    elif priority == 7 or priority == 8:
        print("Emergency ward")
    else:
        print("ICU Admission")
else:
    print("No priority") 