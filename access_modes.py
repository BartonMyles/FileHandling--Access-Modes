with open("example.txt", "w") as file:
    file.write("Line 1: Created using write mode.\n")
    file.write("Line 2: Old content (if any) is erased.\n")

print(">>> After write mode (w):")
with open("example.txt", "r") as file:
    print(file.read())

print("-" * 50)

with open("example.txt", "a") as file:
    file.write("Line 3: Added using append mode.\n")
    file.write("Line 4: This is also appended.\n")

print(">>> After append mode (a):")
with open("example.txt", "r") as file:
    print(file.read())

print("-" * 50)

print(">>> Read mode (r):")
with open("example.txt", "r") as file:
    print(file.read())

print("-" * 50)

print(">>> Read + Write mode (r+):")
with open("example.txt", "r+") as file:
    content = file.read()
    print("Before modification:\n", content)
    file.seek(0)
    file.write("Modified Line 1 (r+ mode).\n")

with open("example.txt", "r") as file:
    print("After modification:\n", file.read())

print("-" * 50)

print(">>> Write + Read mode (w+):")
with open("example.txt", "w+") as file:
    file.write("This overwrites the whole file (w+ mode).\n")
    file.seek(0)
    print(file.read())

print("-" * 50)

print(">>> Append + Read mode (a+):")
with open("example.txt", "a+") as file:
    file.write("Extra line added using a+ mode.\n")
    file.seek(0)
    print(file.read())
