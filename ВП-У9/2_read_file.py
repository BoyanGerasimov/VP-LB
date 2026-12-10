def read_file(filename):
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
