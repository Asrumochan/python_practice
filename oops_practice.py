# Define a circle class to create a circle with radius r using the constructor. 
# Define an Area() method of the class whcih calculates the area of the circle 
# Dedine a Perimeter() method of the class which allows you to calculate the perimeter of the circle
import math
class Circle:
    def __init__(self, radius):
        self.radius = radius
        print("Circle created with radius",radius)

    def Area(self):
        self.area = round(math.pi * (self.radius ** 2),2)

    def Perimeter(self):
        self.perimeter = round(2 * math.pi * self.radius , 2)
c1 = Circle(4)
c1.Area()
c1.Perimeter()
print(c1.area)
print(c1.perimeter)