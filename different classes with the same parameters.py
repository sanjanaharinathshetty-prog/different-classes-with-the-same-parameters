
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)


class Teacher:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Teacher Name:", self.name)
        print("Teacher Age:", self.age)


# Creating objects
s1 = Student("Sanjana", 20)
t1 = Teacher("Ravi", 35)

# Displaying details
s1.display()
t1.display()
