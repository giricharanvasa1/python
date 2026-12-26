class A:
    def show(self):
        print("parent class")

class B(A):
    def display(self):
        print("child class")

b=B()
b.show()
b.display()
