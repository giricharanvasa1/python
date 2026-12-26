#method overloading 
class Person:
    def speak(self):
        print("Person is speaking")


class Student(Person):
    def speak(self):
        print("Student is speaking")


p = Person()
s = Student()

p.speak()
s.speak()