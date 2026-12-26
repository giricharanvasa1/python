#access modifiyers definines attributes and method in the class
# there are three types of access modifiyers know as public,private,protected
#public = no restiction,accessible from any where
# protected= partial restiction(conventional), intended for class and derived class
#private = strong name restiction ,access through name mangling



# public attributes 
# can be accessable inside the class ,outside the class,and inside the dervied class

class person:
    def __init__(self,name):
        self.name=name

p1=person("public")
print(p1.name)

#protected atributes 
#writen useing a single underscore _
#Intended to be accessed within the class and derived classes. Can still be accessed outside the class in Python

class Person:
    def __init__(self, name):
        self._name = name

p1 = Person("protected")
print(p1._name)

#priivate attributes
# Written using double underscores __
# Cannot be accessed directly using the usual attribute name from outside the class.
#Python uses name mangling to make accidental access harder.
class Person:
    def __init__(self, name):
        self.__name = name

p1 = Person("private")

# print(p1.__name)  # AttributeError
print(p1._Person__name)