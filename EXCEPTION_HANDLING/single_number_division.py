try:
    num = (int(input("Enter the number :")))
    print(100 / num)
except ZeroDivisionError:
    print("zero division is not possible")
except ValueError:
    print("enter proper number")
print("End...")