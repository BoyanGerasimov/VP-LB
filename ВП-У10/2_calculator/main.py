import calculator

operations = {
    "+": calculator.add,
    "-": calculator.subtract,
    "*": calculator.multiply,
    "/": calculator.divide,
}

try:
    a = int(input("a = "))
    op = input("Действие (+, -, *, /): ")
    b = int(input("b = "))

    if op in operations:
        print(f"{a} {op} {b} = {operations[op](a, b)}")
    else:
        print("Невалидно действие")
except ValueError:
    print("Грешка: въведете цели числа!")
except ZeroDivisionError:
    print("Грешка: деление на нула!")
