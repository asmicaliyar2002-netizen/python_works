# merge these two list without duplicates
# o/p = [1,2,3,4,5,6,7,8]

list1 = [1,2,3,4,5]
list2 = [4,5,6,7,8]

for i in list2:
    if i not in list1:
        list1.append(i)
print(list1)