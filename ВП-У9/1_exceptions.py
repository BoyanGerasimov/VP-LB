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
    view = memoryview(data)
    data.append(100)


demo("Деление на нула", lambda: 10 / 0)
demo("Невалиден индекс", lambda: [1, 2, 3][5])
demo("Невалиден ключ", lambda: {"a": 1}["b"])
demo("Промяна на заключен буфер", buffer_error)
demo("Невалидно преобразуване", lambda: int("abc"))

print("Йерархия:")
for cls in (ZeroDivisionError, IndexError, KeyError, BufferError, ValueError):
    print(f"  {cls.__name__}: {' -> '.join(c.__name__ for c in cls.__mro__[:-1])}")
