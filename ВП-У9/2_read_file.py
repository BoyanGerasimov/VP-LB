def read_file(filename):
    """Прочита текстов файл и връща съдържанието му като стринг.

    Методът НЕ прихваща изключенията (FileNotFoundError, PermissionError,
    IsADirectoryError, UnicodeDecodeError ...), защото не знае какво трябва да
    се направи при грешка - това решава извикващият код. Ако методът ги
    "погълне" и върне напр. "" или None, грешката ще остане незабелязана.
    Задължението на метода е само да освободи ресурса - файлът се затваря
    винаги благодарение на конструкцията with (дори при изключение).
    """
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()


name = input("Име на файл: ")
try:
    content = read_file(name)
    print("Съдържание на файла:")
    print(content)
except FileNotFoundError:
    print(f"Файлът '{name}' не съществува.")
except PermissionError:
    print(f"Нямате права за четене на '{name}'.")
except IsADirectoryError:
    print(f"'{name}' е директория, а не файл.")
except UnicodeDecodeError:
    print(f"'{name}' не е текстов файл в UTF-8.")
except OSError as e:
    print(f"Грешка при четене: {e}")
