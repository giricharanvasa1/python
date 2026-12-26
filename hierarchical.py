class Shape:
    def area(self):
        print("Calculating area")

class Circle(Shape):
    def draw(self):
        print("Circle")

class Square(Shape):
    def draw(self):
        print("Square")

c = Circle()
s = Square()

c.area()
c.draw()

s.area()
s.draw()