mark = int(input("Enter the mark of the student : "))
family_income = int(input("Enter the annual income : "))
if mark >= 80:
    if family_income <= 2000000:
        print("Student is eligible for Full scholarship")
    else:
        print("Eligible for partial scholarship")
elif mark >= 60 and mark <= 79:
    if family_income <= 1000000:
        print("Student is Eligible for partial scholarship")
    else:
        print("No Scholarship")
else:
    print("No Scholarship")
