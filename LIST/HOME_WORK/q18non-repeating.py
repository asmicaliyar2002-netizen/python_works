list = [2,3,4,2,3,5,6]
for i in list:
    count = 0
    for j in list:
        if i == j:
            count +=1
    if count == 1:
        print("first non repeating element :",i)
        break