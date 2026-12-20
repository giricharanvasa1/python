#opps (object orenited programing)
# object,class
#class can be understaned as presonal datatype which can inculde diffrent data types like int,float,srting ect....
# for examples a class can have two thigs like personatlity and function 
#personalty defines is it a bird,colour,ect
# where as functionalty defines functions of the class ( for example we taken bird as class so its functionaly belike flying ,singing etc )
# objects are real time instance means for a class differnt things can be exsited so for any defining existance we use object 

class Person:
    def setvalue(self, name, age):
        self.name = name
        self.age = age

    def getvalue(self):
        print("Name of the person is:", self.name)
        print("Age of the person is:", self.age)
p = Person()
name = input("Enter name: ")
age = int(input("Enter age: "))
p.setvalue(name, age)
p.getvalue()