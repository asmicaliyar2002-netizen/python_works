n = int(input("Enter the number :")) # 153
length = len(str(n))                 # 3
for i in range(1,n+1):               # i = 1
    temp = i                        # temp = 1
    sum =0
    for j in str(i):      # j in str(i) - 1
        sum = int(j) ** length  # sum = 1 ** 3
    if(sum == temp):
        print("amstrong")
    # else:
    #     print("Not amstrong")

