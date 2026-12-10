import os

filename = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test1.txt")

my_file = open(filename, "r", encoding="utf-8")
for line in my_file:
    print(line, end="")
my_file.close()
