import sys

min_number = sys.maxsize

while True:
    data = input()

    if data == "Stop":
        break

    numbers = int(data)

    if numbers < min_number:
        min_number =numbers

print(min_number)