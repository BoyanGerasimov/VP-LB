def read_positive(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Стойността трябва да е положително число!")
        except ValueError:
            print("Невалидно число!")


def triangle_area(a, h):
    return a * h / 2


def square_area(a):
    return a * a


def rectangle_area(a, b):
    return a * b


def rhombus_area(a, h):
    return a * h


def trapezoid_area(a, b, h):
    return (a + b) * h / 2


print("1 - триъгълник")
print("2 - квадрат")
print("3 - правоъгълник")
print("4 - ромб")
print("5 - трапец")
choice = input("Изберете фигура: ")

if choice == "1":
    a = read_positive("Страна a = ")
    h = read_positive("Височина към a, h = ")
    print(f"Лицето на триъгълника е {triangle_area(a, h)}")
elif choice == "2":
    a = read_positive("Страна a = ")
    print(f"Лицето на квадрата е {square_area(a)}")
elif choice == "3":
    a = read_positive("Страна a = ")
    b = read_positive("Страна b = ")
    print(f"Лицето на правоъгълника е {rectangle_area(a, b)}")
elif choice == "4":
    a = read_positive("Страна a = ")
    h = read_positive("Височина h = ")
    print(f"Лицето на ромба е {rhombus_area(a, h)}")
elif choice == "5":
    a = read_positive("Основа a = ")
    b = read_positive("Основа b = ")
    h = read_positive("Височина h = ")
    print(f"Лицето на трапеца е {trapezoid_area(a, b, h)}")
else:
    print("Невалиден избор")
