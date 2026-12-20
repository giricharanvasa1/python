#attributes are the varables that stores data inside an object or class
#attributes are two types instance atributes and calss atributes
#instance=object; instance attributes can also called as object attributes which is different for every object
#class arrtibutes are same for all object of a class 
class person:
    country ="india"#class attribute
    def __init__(self,name,age):
        self.name=name#Instance attribute
        self.age=age#Instance attribute

    def getvalue(self):
        print("name:",self.name)
        print("age:",self.age)
        print("country:",person.country)

p1=person("charan",22)
p2=person("siddu",23)

p1.getvalue()
p2.getvalue()
#Instance Attributes
#Instance attributes belong to an individual object.
# They are usually created using self.
# They can be accessed inside the class using self.attribute and outside the class using object.attribute.
# Each object can have its own values.
#Class Attributes
# Class attributes belong to the class and are shared by its objects.
# They can be accessed inside the class using self.attribute or ClassName.attribute.
# Outside the class, they can be accessed using ClassName.attribute or object.attribute.#