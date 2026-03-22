class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def display(self):
        print(f"Name: {self.name}, Average Marks: {self.average()}")

s1 = Student("Rahul", [80, 90, 85])
s1.display()