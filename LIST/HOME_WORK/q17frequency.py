#  print the frequency  of every element in a list without using a dictionary
list = [2,3,2,4,3,2]
new = []
for i in list:
    if i not in new:
        count = 0
        for j in list:
            if i == j:
                count += 1
        print([i,count])
        new.append(i)
