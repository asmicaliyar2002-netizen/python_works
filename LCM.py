# LCM is the smallest positive integer that divisible by 2 oor more numbers
# eg : 4,6
# multiple of 4 : 4,8,12,16....
# multiple of 6 :6,12,18....
# common multiples are : 12,24...

num1 = 4
num2 = 5
# for i in range(max(num1,num2),(num1*num2)+1):
#     if i % num1 == 0 and i % num2 == 0:
#         print(i)
#         break

# -------------------------------------------------
for i in range(2,(num1 * num2)):
    m = min(num1,num2) * i
    if m % max(num1,num2) == 0:
        print(m)
        break
