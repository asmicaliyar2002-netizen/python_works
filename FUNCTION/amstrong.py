# define a function to check and return the amstrong number from 100 to 1000

def check_amstrong(n):
    length = len(str(n))
    sum= 0

    for i in str(n):
            sum += int(i) ** length
    return sum == n 

print("amstrong numbers are :")

for i in range(100,1001):
      if check_amstrong(i):
            print(i) 
    