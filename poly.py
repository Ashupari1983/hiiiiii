from abc import ABC, abstractmethod

class parent(ABC):


    @abstractmethod
    def area(self):
        pass

class triangle(parent):

    def __init__(self, base, height):

        self.base = base
        self.height = height
        super().__init__()

    def area(self):
        print("Area of triangle:", 0.5 * self.base * self.height,"sq. cm")

class rectangle(parent):

    def __init__(self, breadth, height):

        self.breadth = breadth
        self.height = height
        super().__init__()

    def area(self):
        print("Area of rectangle:", self.breadth * self.height,"sq. cm")

class square(parent):

    def __init__(self, side):

        self.side = side
        super().__init__()

    def area(self):
        print("Area of square:", self.side**2,"sq. cm")

class parallelogram(parent):

    def __init__(self, base, height):

        self.base = base
        self.height = height
        super().__init__()

    def area(self):
        print("Area of parallelogram:", self.base*self.height,"sq. cm")


ob1 = triangle(3, 6)
print("base:", ob1.base)
print("height:", ob1.height)
ob1.area()

ob2 = rectangle(7, 8)
print("breadth:", ob2.breadth)
print("height:", ob2.height)
ob2.area()

ob3 = square(9)
print("side:", ob3.side)
ob3.area()

ob4 = parallelogram(4, 5)
print("base:", ob4.base)
print("height:", ob4.height)
ob4.area()