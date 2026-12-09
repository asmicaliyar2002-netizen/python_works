# define a class Mark Anlysar
#     method_1 accept the name and mark of 5 subjects
#     method_2 calculate the average
#     method_3 return the student name and average

class Mark():
    def __init__(self,name,marks:list):
        self.marks = marks
        self.name = name
        print(f"hii {name} ")
    def avg(self):
        average = sum(self.marks) / len(self.marks)
        self.average = average
    def display(self):
        print(self.name,self.average)
user = Mark(name = "asmi",marks=[50,60,70,80,90])
user.avg()
user.display()