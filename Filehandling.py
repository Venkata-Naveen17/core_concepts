# 1• Write a Python program using a context manager (with) to open a text file in
# read mode, read the entire content using read(), and print the number of
# characters in the file.

print("=====1q=====")
with open("sample.txt", "r") as file:
    data = file.read()
    print(data)

    print("Number of characters =", len(data))

# 2• Write a program that opens a file using a context manager, reads all lines
# using readlines(), and prints only the lines that contain more than 10
# characters.
print("=====2q=====")
with open("sample.txt", "r") as file:
    lines = file.readlines()
for line in lines:
    if len(line.strip()) > 10:
        print(line.strip())

# 3• Write a program that creates a file and writes 3 lines using write(), reopens
# the same file in append mode, appends 2 more lines, and finally reads and prints
# the complete file content.
print("====3q=====")
with open("data.txt", "w") as file:
    file.write("Line1\n")
    file.write("Line2\n")
    file.write("Line3\n")

with open("data.txt", "a") as file:
    file.write("Line4\n")
    file.write("Line5\n")

with open("data.txt", "r") as file:
    data = file.read()

print(data)
# 4• Write a program that opens a file in read mode, reads the first 10 characters,
# prints the current cursor position using tell(), moves the cursor back to the
# beginning using seek(0), and reads the full content again.
print("====4q=====")
with open("sample.txt", "r") as file:
    first = file.read(10)
    print("First 10 characters:", first)

    print("Current position:", file.tell())

    file.seek(0)

    data = file.read()
    print("Full content:")
    print(data)

# 5• Create a custom context manager using a class that opens a file in write mode
# in the __enter__ method, writes a line to the file, closes the file in the
# __exit__ method, and properly prints or logs any exception information received
# in __exit__.
print("====5q=====")
class MyFile:

    def __enter__(self):
        self.file = open("demo.txt", "w")
        self.file.write("Hello World\n")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        print("Closing file...")
        self.file.close()

        if exc_type:
            print("Exception Type:", exc_type)
            print("Exception Value:", exc_value)

        return False


with MyFile() as f:
    f.write("Python Programming\n")

    # Uncomment to generate exception
    # x = 10/0

# 6• Create a custom context manager using @contextmanager from the contextlib
# module that opens a file, yields the file object, and ensures the file is closed
# even if an exception occurs.
print("====6q=====")
from contextlib import contextmanager

@contextmanager
def my_file(name, mode):
    file = open(name, mode)
    try:
        yield file
    finally:
        print("File closed")
        file.close()


with my_file("sample.txt", "w") as f:
    f.write("Python")

# 7• Write a program using a context manager that opens a file in read mode, uses a
# loop to read the file in small chunks (for example, 5 characters at a time),
# prints the cursor position after each read using tell(), uses seek() to move to
# a specific position, and continues reading from there

print("====7q=====")
with open("sample.txt", "r") as file:

    while True:
        data = file.read(5)

        if not data:
            break

        print("Read:", data)
        print("Cursor position:", file.tell())

    print("\nMoving cursor to position 10")
    file.seek(10)

    print("Current position:", file.tell())

    data = file.read()

    print("Remaining data:", data)