mark = int(input("Enter the mark for finding the result :"))
if mark == 100:
    print("Perfect Score")
elif mark >= 75 and mark <= 99:
    print("Passed with Ditinction")
elif mark >= 50 and mark <= 74:
    print("Passed")
elif mark >= 35 and mark <= 49:
    print("Re-Appear")
else:
    print("Failed")