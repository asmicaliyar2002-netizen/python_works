# prime number from 1000 to 100

for i in range(1000,100,-1):
    # i=1000
    for j in range(2,i):
        #j =2
        if(i % j == 0):
            #print("not prime")
            break
    else:
        print(i)