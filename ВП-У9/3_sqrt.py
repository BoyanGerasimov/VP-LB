import math

try:
    n = int(input("Въведете цяло положително число: "))
    if n < 0:
        raise ValueError("отрицателно число")
    print(math.sqrt(n))
except ValueError:
    print("Invalid Number")
finally:
    print("Good Bye")
