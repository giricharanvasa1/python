#inheritance 
#Inheritance is an OOP concept in which one class acquires the attributes and methods of another class.

#Advantages:
# Code reusability
# Avoids code duplication
# Makes programs easier to maintain



class person: # parent
    age = 20
    def walk(self): # instance basied parameters "self"
        print("i am walking ")

class student(person): #student
    rno=29
    def read(self):
        print("iam reading")

s1 = student() # object
s1.read()
s1.walk()
print(s1.age)
print(s1.rno)

# types of inheritance 
#single inhertiance ,mutiple inheritace ,and multilevel inhertiance
#hierarchial inheritance,and hybrid inheritance

















