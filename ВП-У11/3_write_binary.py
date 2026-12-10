import os

filename = os.path.join(os.path.dirname(os.path.abspath(__file__)), "document.bin")

text = "This is good"
encoded = text.encode("ascii")

file = open(filename, "wb")
file.write(encoded)
file.close()

print("Записано в document.bin:", encoded)
print("ASCII кодове:", list(encoded))
