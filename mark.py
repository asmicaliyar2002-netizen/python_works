mark = int(input("Enter the mark : "))
if mark >=0 and mark <= 100:
    if mark > 90:
        print("A Grade")
    elif mark > 75 and mark <= 90:
        print("B Grade")
    elif mark >= 60 and mark <= 75:
        print("C Grade")
    else:
        print("Failed")
else:
    print("Wrong mark")