# strong number from 10 to 1000

for i in range(10,1000):
    # i = 10
    sum =0
    for j in str(i):
        fact =1
        for k in range(1,int(j)+1):
            fact *= k
        sum += fact
    if(i == sum):
        print("strong")