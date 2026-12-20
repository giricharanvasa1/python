#In Python Object-Oriented Programming, methods are classified into three types:.
# # Instance Method
# Works with individual objects.
# Uses self as the first parameter.
# Can access instance attributes and class attributes.
class Person:
    def display(self):
        print("Hello")

p = Person()
p.display()


#Class Method
# Works with the class itself.
# Uses cls as the first parameter. cls is just a variable name conventionally used in Python. It is not a keyword.
# Declared using @classmethod.
class Person:
    country = "India"

    @classmethod
    def display(cls):
        print(cls.country)

Person.display()

class Person:
    country = "India"

    @classmethod
    def display(person):
        print(person.country)

Person.display()

# Static Method
# Does not require self or cls.
# Declared using @staticmethod.
# Used for related utility functions inside a class.class Person:
class Person:
    @staticmethod
    def display():
        print("Hello")

Person.display()