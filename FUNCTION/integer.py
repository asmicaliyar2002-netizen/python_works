# given an integer n ,return true if n is within 10 of either 100 or 200

 # 90 -110  or 190 -210
 # n =220

def check(n):
    if n < 90 or n > 110:
        print("true")
    elif n < 190 or n > 210:
        print("true")
    else:
        print("false")
check(220)    