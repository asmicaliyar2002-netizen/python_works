# create a class named Calculator and 
# define a method for adding two numbers and 
# product of two numbers

class Calculator():
    def add_nums(self,num1,num2):
        result = num1 + num2
        return result
    def product_nums(self,num1,num2):
        result = num1 * num2
        return result
obj1 = Calculator()
print(obj1.add_nums(3,4))
print(obj1.product_nums(5,2))