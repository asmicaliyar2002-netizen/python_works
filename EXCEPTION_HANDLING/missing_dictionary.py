# wap to acess a missing dictionary key and handle the keyerror

elements = {"name":"arun","age":23,"place":"kochi"}
key = input("enter the key :")
try:
    print(elements[key])
except KeyError:
    print("enter the proper key")
finally:
    print("thank u")