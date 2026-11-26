# Основни изключения в Python (https://docs.python.org/3/library/exceptions.html)
#
# BaseException   - базов клас за ВСИЧКИ вградени изключения. Не се наследява
#                   директно от потребителски изключения. Директни наследници
#                   са и SystemExit, KeyboardInterrupt, GeneratorExit, които
#                   не са "грешки" и затова не трябва да се прихващат случайно.
# Exception       - базов клас за всички обикновени (не системни) изключения.
#                   Потребителските изключения трябва да наследяват него.
# ArithmeticError - базов клас за аритметични грешки: ZeroDivisionError,
#                   OverflowError, FloatingPointError.
# BufferError     - възниква, когато операция с буфер (buffer protocol)
#                   не може да бъде изпълнена.
# LookupError     - базов клас за грешки при невалиден ключ или индекс:
#                   IndexError (списъци, кортежи) и KeyError (речници).


def demo(title, action):
    try:
        action()
    except ArithmeticError as e:
        print(f"{title}: ArithmeticError -> {type(e).__name__}: {e}")
    except LookupError as e:
        print(f"{title}: LookupError -> {type(e).__name__}: {e}")
    except BufferError as e:
        print(f"{title}: BufferError -> {e}")
    except Exception as e:
        print(f"{title}: Exception -> {type(e).__name__}: {e}")


def buffer_error():
    data = bytearray(b"abc")
    view = memoryview(data)  # докато има memoryview, размерът не може да се променя
    data.append(100)


demo("Деление на нула", lambda: 10 / 0)
demo("Невалиден индекс", lambda: [1, 2, 3][5])
demo("Невалиден ключ", lambda: {"a": 1}["b"])
demo("Промяна на заключен буфер", buffer_error)
demo("Невалидно преобразуване", lambda: int("abc"))

print("Йерархия:")
for cls in (ZeroDivisionError, IndexError, KeyError, BufferError, ValueError):
    print(f"  {cls.__name__}: {' -> '.join(c.__name__ for c in cls.__mro__[:-1])}")
