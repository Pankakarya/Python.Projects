class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)


s = Student("Asha", [80, 90, 85])
print(s.name, "avg:", s.average())


            
        
