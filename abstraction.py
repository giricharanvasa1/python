#its a concept of opps which is useful in python 
# abstraction = hiding of unneccesaary details 
# its like for example we send a whatsapp msg to some one the app simply show it went or not but does not shows the interanl networking structure like  (handshake...etc )
# absrtaction can be acheived throght two things in python that are abstract class and abstarct methods 
# which can not used directly in python so we use the concept called modules
#ABC → Abstract Base Class.
# @abstractmethod → Declares a method that subclasses must implement.
#pass → Empty method body; it does nothing.
#

from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass


class Car(Vehicle):

    def horn(self):
        print("Horning...")

    def start(self):
        print("Starting...")


c = Car()

c.horn()
c.start()

