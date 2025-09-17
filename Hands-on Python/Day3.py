# def Triangle(base, height):
#     return 0.5 * base * height

# def Rectangle(length, width):
#     return length * width

# def Circle(radius):
#     return 3.14 * radius ** 2

# def Square(side):
#     return side ** 2

# Name = input("Enter the shape (Triangle, Rectangle, Circle, Square): ").strip()
# if Name == "Triangle" or Name == "Tri" or Name == "tri" or Name == "triangle" or Name == "T" or Name == "t":
#     base = float(input("Enter base of triangle: "))
#     height = float(input("Enter height of triangle: "))
#     print("Area of Triangle:", Triangle(base, height))
# elif Name == "Rectangle" or Name == "Rect" or Name == "rect" or Name == "rectangle" or Name == "R" or Name == "r":
#     length = float(input("Enter length of rectangle: "))
#     width = float(input("Enter width of rectangle: "))
#     print("Area of Rectangle:", Rectangle(length, width))
# elif Name == "Circle" or Name == "Cir" or  Name == "cir" or Name == "circle" or Name == "C" or Name == "c":
#     radius = float(input("Enter radius of circle: "))
#     print("Area of Circle:", Circle(radius))
# elif Name == "Square" or Name == "Sqr" or  Name == "sqr" or Name == "square" or Name == "S" or Name == "s":
#     side = float(input("Enter side of square: "))
#     print("Area of Square:", Square(side))
# else:
#     print("Unknown shape")

def area_of_shape(shape, *dimensions):
    if len(dimensions) not  in (0, None):
        if shape == "Triangle":
            base, height = dimensions
            return 0.5 * base * height
        elif shape == "Rectangle":
            length, width = dimensions
            return length * width
        elif shape == "Circle":
            radius = dimensions[0]
            return 3.14 * radius ** 2
        elif shape == "Square":
            side = dimensions[0]
            return side ** 2
        else:
            print("Unknown shape")
    else:
        print("Invalid dimensions for the shape")

shape = input("Enter the shape (Triangle, Rectangle, Circle, Square): ").strip()
if shape == "t":
    base = float(input("Enter base: "))
    height = float(input("Enter height: "))
    dimensions = (base, height)
    shape_name = "Triangle"
elif shape == "r":
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    dimensions = (length, width)
    shape_name = "Rectangle"
elif shape == "c":
    radius = float(input("Enter radius: "))
    dimensions = (radius,)
    shape_name = "Circle"
elif shape == "s":
    side = float(input("Enter side: "))
    dimensions = (side,)
    shape_name = "Square"
else:
    print("Unknown shape")
    exit()
area = area_of_shape(shape_name, *dimensions)
print(f"Area of {shape_name}: {area}")