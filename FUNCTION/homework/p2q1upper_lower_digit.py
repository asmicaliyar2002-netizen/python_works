# count uppercase/lowercase/digit 
# input : Python123ABC

n = "Python123ABC"
upper_count = 0
lower_count = 0
count = 0
for i in n:
    if i.isupper():
        upper_count += 1
    elif i.islower():
        lower_count += 1
    else:
        count += 1
print(f"upper count : {upper_count} , lower count : {lower_count} , digit count : {count}")