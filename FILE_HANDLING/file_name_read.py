filename = input("enter the file name : ")
try:
    file = open(filename,"r")
    result = file.read()
    print(result)
except FileNotFoundError:
    print("enter correct file name")
print("thank you")

# in "r" mode if the file doesnt exist it will raise a exception FileNotFound