import os

filename = os.path.join(os.path.dirname(os.path.abspath(__file__)), "document.bin")

file = open(filename, "rb")
print(file.read(4))
file.close()

file = open(filename, "rb")
data = file.read()
file.close()
print("Цялото съдържание:", data)
print("Декодирано:", data.decode("ascii"))
