# consturtor is used to obiject creation at the samr tome if you are settin prop
#  means basically in class and object after creatiation you define them instead if defining agin we use the construtor so ot become some what easy to use the code class Person:
#Ikkada setvalue() enduku vadaledu?
#Endukante constructor __init__() object create chesinappude automatic ga execute avuthundi.- __init__() automatic ga call avuthundi.
#name ki Charan assign avuthundi.
#age ki 20 assign avuthundi.
#self.name, self.age attributes create avuthayi.
class Person:
    def __init__(self, name, age):# synatax
        self.name = name
        self.age = age

    def getvalue(self):
        print("Name of the person is:", self.name,
              "Age of the person is:", self.age)
name = input("Enter name: ")
age = int(input("Enter age: "))
p = Person(name, age)
p.getvalue()