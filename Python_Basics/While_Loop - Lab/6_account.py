import sys
max_number= -sys.maxsize

while True:
    entry = input()

    if entry=="Stop":
        break

    number = float(entry)

    if number > max_number:
        max_number = number

print(int(max_number))