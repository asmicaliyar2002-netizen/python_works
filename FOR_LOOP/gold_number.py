# A number is called gold number if :
# it is divisible by 3
# it is not divisible by 5
#the sum of digit is even

# print all gold numbers


n = int(input("Enter the number :"))
for i in range(1,n+1):
    # i =1
    if i % 3 == 0 and i % 5 != 0:
        for j in str(n):
            sum = 0
            for k in range(1,int(j)+1):
                sum += k
            if sum % 2 == 0:
                print(f"{i} is gold number")
            



