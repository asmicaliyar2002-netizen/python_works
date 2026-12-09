# create a class Details that contain 2 methods 
# one for register name and age then other for dis[laying the details

class Details():
    def register(self,name:str,age:int):
        self.name = name
        self.age = age
        return "registered sucessfully"
    def display(self):
        print(self.name)
        print(self.age)
obj1 = Details()
print(obj1.register(name = "Asmi",age = 24))
obj1.display()