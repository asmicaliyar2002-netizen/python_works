# define a function to find numbers divisible by both 3 and 5 from the list given
nums = [10,15,20,30,45,50,60]
# o/p : [15,30,45,60]

result = lambda nums:[i for i in nums if i % 3 == 0 and i % 5 == 0]
print(result(nums))