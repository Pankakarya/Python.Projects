class person:
    def __init__(self, name):
        self.name = name

class Teacher(person):
    def Teach(self):    
        print(self.name, "is doing coding")

t = Teacher("Pankaj Nautiyal")
t.Teach()
        