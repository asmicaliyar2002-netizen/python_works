# given a number n,print the first prime number greater then n


n = 20
for i in range(20,100):   
    for j in range(2,i): 
        if i % j == 0:
            break
    else:
        print(i)
        break