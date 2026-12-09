# wap to grt the index position from the user and display the element from the list

words = ["python","b","c","java","e"]
index = int(input("enter the number :"))
try:
    print(words[index])
except IndexError:
    print("enter a proper position number")
finally: # runs always whether the execution occur or not
    print("thank u")
