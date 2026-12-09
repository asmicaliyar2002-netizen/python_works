# fibonaccii numbers
# ==================

n = 10
a = 0
b = 1
# print(a,b,end=" ")
for i in range(n+1):
    print(a,end=" ")
    c = a + b
    a = b
    b = c
    # print(c,end=" ")