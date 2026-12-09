#create a lambda that return pass if the mark is above 40 otherwise fail

result = lambda mark:"pass" if mark >= 40 else "fail"
print(result(45))