class Parent(object):
    def car(self):
        print("maruthi 800")
    def bike(self):
        print("royal enfield")
class Child(Parent): # inheriting the parent class
    pass
obj1 = Child()
obj1.bike() # calling methods from parent class due to inheritance
