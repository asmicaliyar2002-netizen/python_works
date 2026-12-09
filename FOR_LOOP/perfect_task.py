# perfect numbers from 1000 to 100

for i in range(1000,99,-1):
    # i = 1000    1000   = 1,2,5,10..
    sum = 0
    for j in range(1,i):  # 1,1000   
        if i % j == 0:
            sum += j
    if sum == i:
        print("perfect")
    else:
        print("not perfect")
